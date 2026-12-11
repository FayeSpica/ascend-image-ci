# syntax=docker/dockerfile:1
ARG ASCEND_BASE
FROM ${ASCEND_BASE}

RUN --mount=type=bind,target=/tmp/flash-attn-wheel \
    python3 -m pip install --no-index --no-deps --no-cache-dir /tmp/flash-attn-wheel/*.whl \
    && python3 -c 'from importlib.metadata import version; assert version("flash-attn-npu") == "0.6.0.post2"'
