from __future__ import annotations

import asyncio
from collections.abc import Callable
from dataclasses import dataclass
import logging
import re
from typing import Any
from unittest.mock import patch

import pytest
from fastmcp.server.middleware import MiddlewareContext
from fastmcp.tools import ToolResult

from quran_mcp.middleware.grounding_gate import (
    GroundingGatekeeperMiddleware,
    _NONCE_FOOTER_TEMPLATE,
)

_IDENTITY_PATCH = "quran_mcp.lib.context.request.resolve_client_identity"
_NONCE_RE = re.compile(r"gnd-[0-9a-f]{16}")


@dataclass
class FakeMessage:
    name: str = ""
    arguments: dict[str, Any] | None = None
    identity: str = "openai-conv:abc"


def _make_context(
    tool_name: str,
    arguments: dict[str, Any] | None = None,
    identity: str = "openai-conv:abc",
) -> MiddlewareContext:
    return MiddlewareContext(
        message=FakeMessage(name=tool_name, arguments=arguments, identity=identity)
    )


def _text_result(text: str = "ok") -> ToolResult:
    return ToolResult(content=text)


def _structured_result(sc: dict[str, Any]) -> ToolResult:
    return ToolResult(content="ok", structured_content=sc)


async def _passthrough(context: MiddlewareContext) -> ToolResult:
    return _text_result("rules text")


async def _sc_next(context: MiddlewareContext) -> ToolResult:
    return _structured_result({"warnings": None})


async def _yielding_rules_next(context: MiddlewareContext) -> ToolResult:
    await asyncio.sleep(0)
    return _text_result("rules text")


async def _yielding_sc_next(context: MiddlewareContext) -> ToolResult:
    await asyncio.sleep(0)
    return _structured_result({"warnings": None})


def _extract_nonce(result: ToolResult) -> str:
    for block in result.content:
        text = getattr(block, "text", None)
        if isinstance(text, str):
            match = _NONCE_RE.search(text)
            if match is not None:
                return match.group(0)
    raise AssertionError("No issued nonce found in tool result content")


@pytest.fixture
def gate() -> GroundingGatekeeperMiddleware:
    return GroundingGatekeeperMiddleware(authority_a_enabled=False)


class TestMalformedNonceTypes:
    @pytest.mark.parametrize("value", [42, True, False, None, ["gnd-abc"], {"nonce": "gnd-abc"}])
    def test_invalid_types_return_false(self, gate, value):
        assert gate._validate_nonce(value) is False


class TestOversizedNonce:
    def test_1000_char_string_returns_false(self, gate):
        assert gate._validate_nonce("a" * 1000) is False


class TestNonceUniqueness:
    def test_100_nonces_all_unique(self, gate):
        nonces = {gate._issue_nonce() for _ in range(100)}
        assert len(nonces) == 100


class TestNonceReplay:
    def test_same_nonce_validates_twice(self, gate):
        nonce = gate._issue_nonce()
        assert gate._validate_nonce(nonce) is True
        assert gate._validate_nonce(nonce) is True


class TestServerRestartInvalidation:
    def test_old_nonce_fails_on_new_instance(self):
        gate_old = GroundingGatekeeperMiddleware(authority_a_enabled=False)
        nonce = gate_old._issue_nonce()
        assert gate_old._validate_nonce(nonce) is True

        gate_new = GroundingGatekeeperMiddleware(authority_a_enabled=False)
        assert gate_new._validate_nonce(nonce) is False


class TestDualFormatNonceFooter:
    def test_footer_contains_key_value_format(self):
        rendered = _NONCE_FOOTER_TEMPLATE.format(nonce="gnd-test1234")
        assert "GROUNDING_NONCE: gnd-test1234" in rendered

    def test_footer_contains_xml_format(self):
        rendered = _NONCE_FOOTER_TEMPLATE.format(nonce="gnd-test1234")
        assert "<grounding_nonce>gnd-test1234</grounding_nonce>" in rendered

    def test_both_formats_carry_same_nonce(self):
        nonce = "gnd-abc123def456"
        rendered = _NONCE_FOOTER_TEMPLATE.format(nonce=nonce)
        assert f"GROUNDING_NONCE: {nonce}" in rendered
        assert f"<grounding_nonce>{nonce}</grounding_nonce>" in rendered


class TestWhitespaceHandling:
    def test_raw_whitespace_padded_nonce_fails(self, gate):
        nonce = gate._issue_nonce()
        assert gate._validate_nonce(f"  {nonce}  ") is False

    def test_stripped_nonce_validates(self, gate):
        nonce = gate._issue_nonce()
        padded = f"  {nonce}  "
        assert gate._validate_nonce(padded.strip()) is True


class TestEmptyStringNonce:
    def test_empty_string_returns_false(self, gate):
        assert gate._validate_nonce("") is False


class TestNonceWithoutPrefix:
    def test_missing_gnd_prefix_returns_false(self, gate):
        assert gate._validate_nonce("abcdef0123456789") is False

    def test_wrong_prefix_returns_false(self, gate):
        assert gate._validate_nonce("xyz-abcdef0123456789") is False


class TestExtendedNonceSanitization:
    @pytest.mark.asyncio
    @pytest.mark.parametrize(
        ("label", "wrapper"),
        [
            ("single_backticks", lambda n: f"`{n}`"),
            ("triple_backticks", lambda n: f"```{n}```"),
            ("key_value_upper", lambda n: f"GROUNDING_NONCE: {n}"),
            ("key_value_lower", lambda n: f"grounding_nonce: {n}"),
            ("xml_upper", lambda n: f"<GROUNDING_NONCE>{n}</GROUNDING_NONCE>"),
            ("xml_mixed", lambda n: f"<Grounding_Nonce>{n}</Grounding_Nonce>"),
            ("xml_multiline", lambda n: f"<grounding_nonce>\n  {n}\n</grounding_nonce>"),
            ("nested_kv_backticks", lambda n: f"GROUNDING_NONCE: `{n}`"),
            ("nested_xml_backticks", lambda n: f"<grounding_nonce>`{n}`</grounding_nonce>"),
            ("outer_backticks_kv", lambda n: f"`GROUNDING_NONCE: {n}`"),
            ("outer_backticks_xml", lambda n: f"`<grounding_nonce>{n}</grounding_nonce>`"),
            (
                "deeply_nested",
                lambda n: f"`GROUNDING_NONCE: <grounding_nonce>`{n}`</grounding_nonce>`",
            ),
        ],
    )
    async def test_wrapped_nonce_suppresses_end_to_end(
        self,
        gate: GroundingGatekeeperMiddleware,
        label: str,
        wrapper: Callable[[str], str],
    ):
        with patch(_IDENTITY_PATCH, return_value="openai-conv:abc"):
            rules_result = await gate.on_call_tool(
                _make_context("fetch_grounding_rules"),
                _passthrough,
            )
            nonce = _extract_nonce(rules_result)
            result = await gate.on_call_tool(
                _make_context("fetch_quran", {"grounding_nonce": wrapper(nonce)}),
                _sc_next,
            )

        assert result.structured_content is not None, label
        assert "grounding_rules" not in result.structured_content, label

    @pytest.mark.asyncio
    async def test_unmatched_single_backtick_fails_end_to_end(
        self,
        gate: GroundingGatekeeperMiddleware,
        caplog: pytest.LogCaptureFixture,
    ):
        with patch(_IDENTITY_PATCH, return_value="openai-conv:abc"):
            rules_result = await gate.on_call_tool(
                _make_context("fetch_grounding_rules"),
                _passthrough,
            )
            nonce = _extract_nonce(rules_result)
            with caplog.at_level(logging.INFO, logger="quran_mcp.middleware.grounding_gate"):
                result = await gate.on_call_tool(
                    _make_context("fetch_quran", {"grounding_nonce": f"`{nonce}"}),
                    _sc_next,
                )

        assert result.structured_content is not None
        assert "grounding_rules" in result.structured_content
        assert "invalid nonce" in caplog.text

    @pytest.mark.asyncio
    @pytest.mark.parametrize(
        "blank_value",
        [
            "   ",
            "``",
            "`  `",
            "GROUNDING_NONCE:   ",
            "<grounding_nonce>  </grounding_nonce>",
        ],
    )
    async def test_empty_after_sanitization_logs_no_nonce(
        self,
        gate: GroundingGatekeeperMiddleware,
        caplog: pytest.LogCaptureFixture,
        blank_value: str,
    ):
        with (
            patch(_IDENTITY_PATCH, return_value="openai-conv:abc"),
            caplog.at_level(logging.INFO, logger="quran_mcp.middleware.grounding_gate"),
        ):
            result = await gate.on_call_tool(
                _make_context("fetch_quran", {"grounding_nonce": blank_value}),
                _sc_next,
            )

        assert result.structured_content is not None
        assert "grounding_rules" in result.structured_content
        assert "no nonce" in caplog.text
        assert "invalid nonce" not in caplog.text


class TestConcurrentNonceOperations:
    @pytest.mark.asyncio
    async def test_concurrent_on_call_tool_issuance_and_validation(
        self,
        gate: GroundingGatekeeperMiddleware,
    ):
        wrappers: list[Callable[[str], str]] = [
            lambda n: n,
            lambda n: f"<grounding_nonce>{n}</grounding_nonce>",
            lambda n: f"GROUNDING_NONCE: {n}",
            lambda n: f"GROUNDING_NONCE: `{n}`",
            lambda n: f"<grounding_nonce>`{n}`</grounding_nonce>",
        ]

        async def issue_and_validate(idx: int) -> tuple[str, ToolResult]:
            rules_result = await gate.on_call_tool(
                _make_context("fetch_grounding_rules", identity=f"openai-conv:c-{idx}"),
                _yielding_rules_next,
            )
            nonce = _extract_nonce(rules_result)
            wrapped = wrappers[idx % len(wrappers)](nonce)
            gated_result = await gate.on_call_tool(
                _make_context(
                    "fetch_quran",
                    {"grounding_nonce": wrapped},
                    identity=f"openai-conv:c-{idx}",
                ),
                _yielding_sc_next,
            )
            return nonce, gated_result

        with patch(_IDENTITY_PATCH, side_effect=lambda ctx, fallback="": ctx.message.identity):
            outcomes = await asyncio.gather(*[issue_and_validate(i) for i in range(50)])

        nonces = [nonce for nonce, _ in outcomes]
        assert len(set(nonces)) == 50
        for nonce, result in outcomes:
            assert nonce in gate._valid_nonces
            assert result.structured_content is not None
            assert "grounding_rules" not in result.structured_content

    @pytest.mark.asyncio
    async def test_concurrent_authority_a_on_call_tool(self):
        gate_a = GroundingGatekeeperMiddleware(authority_a_enabled=True)

        async def ack_and_call(idx: int) -> ToolResult:
            identity = f"openai-conv:session-{idx}"
            await gate_a.on_call_tool(
                _make_context("fetch_grounding_rules", identity=identity),
                _yielding_rules_next,
            )
            return await gate_a.on_call_tool(
                _make_context("fetch_quran", identity=identity),
                _yielding_sc_next,
            )

        with patch(_IDENTITY_PATCH, side_effect=lambda ctx, fallback="": ctx.message.identity):
            results = await asyncio.gather(*[ack_and_call(i) for i in range(20)])
            unacked_result = await gate_a.on_call_tool(
                _make_context("fetch_quran", identity="openai-conv:unacked"),
                _yielding_sc_next,
            )

        for result in results:
            assert result.structured_content is not None
            assert "grounding_rules" not in result.structured_content

        assert unacked_result.structured_content is not None
        assert "grounding_rules" in unacked_result.structured_content

    @pytest.mark.asyncio
    async def test_concurrent_max_nonces_eviction_on_call_tool(
        self,
        gate: GroundingGatekeeperMiddleware,
        monkeypatch: pytest.MonkeyPatch,
    ):
        monkeypatch.setattr("quran_mcp.middleware.grounding_gate._MAX_NONCES", 20)

        with patch(_IDENTITY_PATCH, return_value="openai-conv:abc"):
            first_rules = await gate.on_call_tool(
                _make_context("fetch_grounding_rules"),
                _yielding_rules_next,
            )
            first_nonce = _extract_nonce(first_rules)

            async def issue_one() -> ToolResult:
                return await gate.on_call_tool(
                    _make_context("fetch_grounding_rules"),
                    _yielding_rules_next,
                )

            async def query_one() -> ToolResult:
                return await gate.on_call_tool(
                    _make_context("fetch_quran", {"grounding_nonce": first_nonce}),
                    _yielding_sc_next,
                )

            tasks: list[Any] = []
            for _ in range(40):
                tasks.append(issue_one())
                tasks.append(query_one())
            await asyncio.gather(*tasks)

            assert len(gate._valid_nonces) == 20
            assert gate._validate_nonce(first_nonce) is False

            evicted_result = await gate.on_call_tool(
                _make_context("fetch_quran", {"grounding_nonce": first_nonce}),
                _yielding_sc_next,
            )
            kept_nonce = next(iter(gate._valid_nonces))
            kept_result = await gate.on_call_tool(
                _make_context("fetch_quran", {"grounding_nonce": kept_nonce}),
                _yielding_sc_next,
            )

        assert evicted_result.structured_content is not None
        assert "grounding_rules" in evicted_result.structured_content
        assert kept_result.structured_content is not None
        assert "grounding_rules" not in kept_result.structured_content

