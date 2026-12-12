# DCC Buddy for Tracy

<picture>
  <source media="(max-width: 540px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/dcc-mcp/artwork/93d5f7b55ddb6877c1e3857d3e64252e6b17d667/studio/adapters/tracy/icon-dark.svg" width="32" height="32">
  <source media="(max-width: 540px)" srcset="https://raw.githubusercontent.com/dcc-mcp/artwork/93d5f7b55ddb6877c1e3857d3e64252e6b17d667/studio/adapters/tracy/icon-light.svg" width="32" height="32">
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/dcc-mcp/artwork/93d5f7b55ddb6877c1e3857d3e64252e6b17d667/studio/adapters/tracy/lockup-dark.svg">
  <img src="https://raw.githubusercontent.com/dcc-mcp/artwork/93d5f7b55ddb6877c1e3857d3e64252e6b17d667/studio/adapters/tracy/lockup-light.svg" alt="DCC Buddy for Tracy" width="600">
</picture>

Tracy frame-profiler capture and offline zone analysis for DCC-MCP.

Tracy is a client/server profiler: the target must be built with Tracy instrumentation (C/C++, Rust, C#, Python, or another supported binding). This adapter controls the official `tracy-capture` and `tracy-csvexport` utilities; it does not inject Tracy into an uninstrumented process.

<!-- dcc-mcp-coverage-pointer:start -->
<!-- Generated from dcc-mcp-catalog.yml by scripts/generate_adapter_pointer.py in dcc-mcp/dcc-mcp-core. Do not edit by hand. -->
## Part of the DCC Buddy host matrix

**dcc-mcp-tracy** — Tracy profiler adapter for DCC Buddy — capture instrumented
applications, export trace CSV data and analyze zone timing.

It is one of **49 host adapters** in the DCC Buddy catalog. Every adapter speaks the
same MCP protocol and builds on the same core runtime contract; each one exposes the
tools its own host needs on top of that.

- [All host adapters and install metadata](https://dcc-mcp.github.io/ecosystem)
- [Host matrix on the core README](https://github.com/dcc-mcp/dcc-mcp-core#readme)
- [Showcase](https://dcc-mcp.github.io/showcase)

This block is generated from the catalog entry in
[`dcc-mcp-catalog.yml`](https://github.com/dcc-mcp/dcc-mcp-core/blob/main/dcc-mcp-catalog.yml).
Re-run the generator after changing the catalog.
<!-- dcc-mcp-coverage-pointer:end -->

## Install and enable

<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/dcc-mcp/artwork/93d5f7b55ddb6877c1e3857d3e64252e6b17d667/studio/adapters/tracy/icon-dark.svg">
    <img src="https://raw.githubusercontent.com/dcc-mcp/artwork/93d5f7b55ddb6877c1e3857d3e64252e6b17d667/studio/adapters/tracy/icon-light.svg" width="32" height="32" alt="" align="middle">
  </picture>
  The service uses <code>tracy-capture</code> and <code>tracy-csvexport</code>. Live capture requires an instrumented target.
</p>

Use the official DCC Buddy CLI (`dccmcp`, with `dcc-mcp-cli` as its compatibility alias) to install this adapter. This is the standard path for agent and shell workflows.

```bash
# Linux and macOS
curl -fsSL https://raw.githubusercontent.com/dcc-mcp/dcc-mcp-cli/main/scripts/install-cli.sh | sh

# Windows PowerShell
powershell -ExecutionPolicy Bypass -c "irm https://raw.githubusercontent.com/dcc-mcp/dcc-mcp-cli/main/scripts/install-cli.ps1 | iex"
```

```bash
dccmcp update check
dccmcp update
dccmcp install --dcc-type tracy --execute
```

The CLI defers service registration: the install command generates a plan and installs the package, but does not start or register a Tracy instance. Start the standalone adapter service in a separate terminal:

```bash
dcc-mcp-tracy
```

It listens on port `8766` by default (`DCC_MCP_TRACY_PORT` overrides it) and registers itself once live. In another shell, confirm readiness before discovering tools:

```bash
dccmcp wait-ready --dcc-type tracy
dccmcp search --query "<task>" --dcc-type tracy
dccmcp load-skill tracy-capture --dcc-type tracy
```

The adapter needs `dcc-mcp-core` 0.22.2 or newer. The CLI loads the Tracy skills through the adapter entry point; use `search` to locate a tool and `load-skill` if a skill is not active. MCP clients can use the adapter's MCP endpoint directly.

Install Tracy separately and set `DCC_MCP_TRACY_CAPTURE` and `DCC_MCP_TRACY_CSVEXPORT`, or put the utilities on `PATH`. On Windows, if a requested utility cannot be resolved, including when a configured path is invalid, the adapter reuses a recent cached release or attempts to download and cache the latest official Tracy release. The download can fail if the release archive or requested utility is unavailable. Set `DCC_MCP_TRACY_AUTO_DOWNLOAD=0` to require a local installation; use `DCC_MCP_RUNTIME_CACHE` to choose the cache root. Linux/macOS currently require local Tracy binaries because the official release does not ship those desktop bundles.

The `pip install dcc-mcp-tracy` path remains available for Python environments and development only. It does not install or configure the CLI.

## Workflow

1. Build/run the instrumented game, engine, Unity native plugin, Unreal module, or gateway process.
2. Call `tracy_capture__capture_trace` with the client address and `.tracy` output path.
3. Call `tracy_analysis__export_csv`, then `tracy_analysis__summarize_csv` to identify high-variance zones.

The adapter invokes subprocesses with `shell=False`, validates trace/output extensions, and never accepts a shell command.
`export_csv` replaces an existing CSV at the output path; choose a new path to
preserve prior results.

## Development

```bash
uv sync --extra dev
uv run pytest
uv run ruff check src tests
```

Tracy is maintained independently at https://github.com/wolfpld/tracy.
