# CLAUDE.md

Context for AI assistants working in this repository.

The Unraid Community Applications template for the Model Delivery registry
(<https://github.com/model-delivery/registry>). One template,
`model-delivery-registry.xml`, and its icon. Read `README.md` first.

- **What the template says must be true of the registry's latest release**:
  each variable's name, default and description is checked against the
  registry's configuration reference (`docs/configuration.md`) when it is
  added or changed.
  The template uses the `latest` image tag, so it needs no change per
  release unless a setting it names changes.
- **`--user 99:100` stays in Extra Parameters.** The image runs as a
  non-root user that cannot write to a folder Unraid created; with a
  bind-mounted folder owned by 99:100 the registry starts only when run as
  that user. This was tested against the published image; test it again
  before changing it.
- **No secret has a value or a default in the template**, and each is
  masked. `scripts/test.py` checks it.
- The template and the icon are fetched by address from this repository's
  `main` branch. Renaming either file breaks installed copies; do not.
- `task check` must pass before a commit; it needs Python and no network.
- Workflows are named for their trigger (`pull-request.yaml`,
  `merge.yaml`); the checks live once, in `quality.yaml`. Actions are
  pinned by commit SHA.
- This repository is public. Nothing about private repositories, hosting
  or company setup goes into it.
