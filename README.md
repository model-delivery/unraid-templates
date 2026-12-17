# Unraid template for Model Delivery

A [Community Applications](https://unraid.net/community/apps) template that
runs the [Model Delivery registry](https://github.com/model-delivery/registry),
a self-hosted registry and Hugging Face mirror for AI models and datasets,
as a container on Unraid.

## Install

Until the template is listed in Community Applications, add it by hand:

1. On the Unraid server, save
   [`model-delivery-registry.xml`](https://raw.githubusercontent.com/model-delivery/unraid-templates/main/model-delivery-registry.xml)
   to `/boot/config/plugins/dockerMan/templates-user/`.
2. In the Docker tab choose **Add Container**, and pick
   `model-delivery-registry` from the template list.
3. Set the **Data** path to a share with room for model files, and apply.
4. Open the container's log and copy the admin token it prints on first
   start. The web UI is at `http://<server>:8080`.

Then, on the machines that download:

```bash
export HF_ENDPOINT=http://<server>:8080
```

The [registry's README](https://github.com/model-delivery/registry#quick-start)
takes it from there.

## What the template sets

| Setting | Default | |
|---|---|---|
| Web UI and API port | `8080` | |
| Data | `/mnt/user/appdata/model-delivery-registry` | Model files, the database and backups. |
| Fetch on demand | `false` | `true` lets the registry fetch from Hugging Face what it does not hold yet, the first time it is asked for. |
| Require a token to download | `false` | |
| Hugging Face token | empty | For private and gated repositories. |
| Check followed repositories every | `0` (off) | Advanced. |
| Upstream | `https://huggingface.co` | Advanced. |
| Admin token | generated | Advanced. |

Every other setting in the
[registry's configuration reference](https://github.com/model-delivery/registry/blob/main/docs/configuration.md)
can be added as a variable.

## Two things to know

- **The container runs as user 99, group 100** (`--user 99:100` in Extra
  Parameters), the owner Unraid gives the folders it creates. The image's
  own user is a different one and cannot write to such a folder: without
  this the registry stops at start with `permission denied`. If you point
  Data at a folder with another owner, change the numbers to match.
- **The image has no shell.** It contains the one program and nothing
  else, so the Console button has nothing to open. Run registry commands
  from the Unraid terminal instead:
  `docker exec -e MODELCTL_TOKEN=md_... model-delivery-registry /modelctl mirror openai-community/gpt2`

## The image tag

The template uses `latest`, so Unraid's own update check offers each new
release. Some releases change the database in a way the previous version
cannot read; the [release notes](https://github.com/model-delivery/registry/releases)
say so at the top, and say to take a backup first.

## Working here

```bash
task check     # the template's test; no network
```

Problems with the registry itself belong in
[its issues](https://github.com/model-delivery/registry/issues); problems
with the template belong here.

## Licence

Apache License 2.0. Copyright 2026 Spectrum Labs LLC.
