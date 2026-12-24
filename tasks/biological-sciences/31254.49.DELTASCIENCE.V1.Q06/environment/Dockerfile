FROM registry.dp.tech/public/python@sha256:a1e02e1f538d671ab70b51fdad5df7dee0be8cda84a966f262c1553f17340b0c
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /workspace/public
COPY public/ /workspace/public/
COPY SETUP.md /workspace/SETUP.md
RUN mkdir -p /logs/agent /logs/verifier
