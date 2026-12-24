FROM registry.dp.tech/public/python@sha256:a1e02e1f538d671ab70b51fdad5df7dee0be8cda84a966f262c1553f17340b0c
ENV DEBIAN_FRONTEND=noninteractive PYTHONDONTWRITEBYTECODE=1
RUN apt-get update && apt-get install -y --no-install-recommends bash ca-certificates curl git openssh-client xz-utils build-essential && rm -rf /var/lib/apt/lists/*
RUN python -m venv /opt/quantum/legacy && /opt/quantum/legacy/bin/pip install --no-cache-dir numpy==2.2.6 scipy==1.15.3 \
 && python -m venv /opt/quantum/modern && /opt/quantum/modern/bin/pip install --no-cache-dir numpy==2.3.5 scipy==1.17.1
WORKDIR /app

COPY . /tests/
ENV PATH="/opt/quantum/legacy/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin"
