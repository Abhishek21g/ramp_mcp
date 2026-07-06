# Docker / Glama

Build and smoke-test locally:

```bash
docker build -t ramp-mcp .
docker run --rm -i \
  -e RAMP_CLIENT_ID=your_client_id \
  -e RAMP_CLIENT_SECRET=your_client_secret \
  -e RAMP_ENV=demo \
  ramp-mcp -s transactions:read
```

Glama listing: after merge, maintainers claim [ramp-public/ramp-mcp](https://glama.ai/mcp/servers/ramp-public/ramp-mcp) and point the admin Dockerfile page at this file.

Fixes https://github.com/ramp-public/ramp_mcp/issues/1
