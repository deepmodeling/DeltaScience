FROM registry.dp.tech/public/python@sha256:a1e02e1f538d671ab70b51fdad5df7dee0be8cda84a966f262c1553f17340b0c
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
RUN python3 -m pip install --no-cache-dir numpy==2.3.5 pandas==2.3.3 python-dateutil==2.9.0.post0 pytz==2025.2 tzdata==2025.3 six==1.17.0
COPY . /tests/
WORKDIR /tests
RUN mkdir -p /logs/verifier /workspace \
 && cd /tests/payload/private/reference_outputs_v2 \
 && cat relative_views.tsv.gz.part1 relative_views.tsv.gz.part2 > relative_views.tsv.gz \
 && echo "1dc434f9e729e4f022656048ac51163fbd42a6c7692f84364c0c30b29a918676  relative_views.tsv.gz" | sha256sum -c - \
 && rm relative_views.tsv.gz.part1 relative_views.tsv.gz.part2
