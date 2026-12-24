FROM registry.dp.tech/public/pkscience-lkm-0006-agent@sha256:331f34b05ffbbd98bdbf01fb28ef52850daabb4a5886374cc12f53dcad005a1e
LABEL com.volcengine.mlplatform.builder="" \
      com.volcengine.mlplatform.pipeline=""
RUN rm -rf /opt/ml-platform \
    && if [ -f /root/.bashrc ]; then sed -i '/\/opt\/ml-platform\/configure-sources\/auto-configure\.sh/d' /root/.bashrc; fi
