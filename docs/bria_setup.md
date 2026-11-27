# Bria Houdini tools — pipeline integration

How Bria's [Houdini-tools](https://github.com/Bria-AI/Houdini-tools) plug into this workstation. Same model as Deadline: a separate sibling repo, wired in via a Houdini package.

## Layout

```
~/projects/
  Houdini-PC-pipeline/   # this repo
  Houdini-tools/         # Bria-AI/Houdini-tools (cloned sibling)
```

The Bria repo is not vendored. Pull updates with `git pull` inside `Houdini-tools/`.

## Houdini package wiring

`~/houdini21.0/packages/bria.json`:

```json
{
    "env": [
        { "BRIA_HOUDINI_REPO": "/home/maxborg/projects/Houdini-tools" },
        { "PYTHONPATH": { "value": "$BRIA_HOUDINI_REPO", "method": "prepend" } }
    ],
    "path": "$BRIA_HOUDINI_REPO/bria_houdini"
}
```

Two paths are doing different jobs:
- `"path"` → `$REPO/bria_houdini` is what Houdini adds to `HOUDINI_PATH` to auto-discover the conventional subdirs below.
- `PYTHONPATH` → `$REPO` (the parent), because the python panel imports `from bria_houdini.ui.bria_dashboard import …` — that requires the *parent* of `bria_houdini/` on `sys.path` so `bria_houdini` is importable as a package.

`"path"` adds `bria_houdini/` to `HOUDINI_PATH`, which Houdini scans for the conventional subdirs:

| Subdir | Auto-discovered as |
|---|---|
| `otls/` | `HOUDINI_OTLSCAN_PATH` (Bria HDAs) |
| `toolbar/` | `HOUDINI_TOOLBAR_PATH` (Bria AI shelf) |
| `python_panels/` | `HOUDINI_PYTHON_PANEL_PATH` (Bria Dashboard) |
| `config/Icons/` | Node icons |
| `help/nodes/` | Help cards |

No pip install — Bria's tools run on Python stdlib + Houdini built-ins.

## Verifying

1. Launch Houdini.
2. **Windows → Shelves → Bria AI** — the shelf should appear with Bria tools.
3. **Tab in /obj or /img** — Bria HDAs (`bria_enhancer`, `bria_rmbg_v2`, `bria_upscale_v2`, etc.) should show in the Tab menu.
4. **Windows → Python Panel → Bria Dashboard** — the panel should open.

If anything is missing, check `Help → About Houdini → Show Details` for `HOUDINI_PATH` and confirm `bria_houdini/` is listed.

## Relationship to the pipeline package

Bria's tools are independent. They don't call `pipeline.*` and the pipeline doesn't call them. They coexist at the package layer only — same as Deadline.

If Bria's outputs need to be published into a project's `publish/` tree later, write a thin glue module in `python/pipeline/` rather than editing the Bria repo.
