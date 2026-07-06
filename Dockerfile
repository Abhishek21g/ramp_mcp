# Glama-compatible image for the open-source Ramp MCP server (stdio transport).
# Runtime credentials are injected via environment variables — never bake secrets in.
FROM python:3.10-slim

LABEL org.opencontainers.image.source="https://github.com/ramp-public/ramp_mcp"
LABEL org.opencontainers.image.description="Ramp MCP server — SQL/ETL interface to Ramp Developer API"

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    RAMP_ENV=demo

WORKDIR /app

RUN apt-get update \
    && apt-get install -y --no-install-recommends curl ca-certificates \
    && rm -rf /var/lib/apt/lists/* \
    && curl -LsSf https://astral.sh/uv/install.sh | sh

ENV PATH="/root/.local/bin:${PATH}"

COPY pyproject.toml uv.lock README.md ./
COPY src ./src

RUN uv sync --frozen --no-dev

# Default scopes match README quick-start; override at runtime with -e or docker run args.
ENV RAMP_MCP_SCOPES="transactions:read,reimbursements:read,bills:read"

ENTRYPOINT ["uv", "run", "ramp-mcp"]
CMD ["-s", "transactions:read,reimbursements:read,bills:read"]
