ARG ASCEND_BASE
FROM ${ASCEND_BASE}

COPY flash_attn_npu-0.6.0.post2-*.whl /tmp/flash-attn-wheel/
RUN python3 -m pip install --no-index --no-deps --no-cache-dir /tmp/flash-attn-wheel/*.whl \
    && python3 -c 'from importlib.metadata import version; assert version("flash-attn-npu") == "0.6.0.post2"' \
    && rm -r /tmp/flash-attn-wheel
