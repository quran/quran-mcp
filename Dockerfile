FROM node AS apps-builder
RUN build
FROM python AS test
RUN check
FROM python AS runtime
CMD serve
