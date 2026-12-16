# DeSlop CLI

Small, dependency-free command-line helpers for projects using DeSlop.

## Install from a local checkout

From the root of this repository:

```sh
python -m pip install -e ./cli
```

Then run `deslop --help`.

## Commands

### Initialize a project

```sh
deslop init
deslop init --authority material-3
```

Creates `.deslop/config.json` in the current directory. It will not overwrite an existing config unless `--force` is supplied. The authority is optional: keep it unset if the project has not chosen one yet.

### Audit design-system integrity

```sh
deslop audit
```

Scans common web source files for recognizable design-system token/import markers. It reports likely conflicts with the configured primary authority and respects explicitly listed `allowed_sources`.

This is a heuristic, not a visual or accessibility review. A clean result does not certify the interface, and a warning should be reviewed before changing dependencies or code. The scanner deliberately does not treat utility CSS frameworks as visual authorities by themselves.

### Generate platform tokens

```sh
deslop tokens generate
deslop tokens generate --repo /path/to/deslop
```

Runs the repository's existing `scripts/generate_platform_tokens.py`. Run it from a DeSlop checkout, or pass the checkout path with `--repo`.

## Configuration

`.deslop/config.json`:

```json
{
  "version": 1,
  "primary_authority": "material-3",
  "allowed_sources": []
}
```

Use a stable identifier for `primary_authority`. Recognized identifiers currently include `material-3`, `fluent-2`, `carbon`, `primer`, `radix`, `bootstrap`, `mui`, and `chakra`. `allowed_sources` documents intentional additional sources; it does not make incompatible tokens compatible.

## Development

```sh
python -m unittest discover -s cli/tests -v
```
