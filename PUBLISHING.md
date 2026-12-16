# Maintaining the index

## Public projects

Add a row to `projects.json` with the category, public repository name under robin994 and its display name, description and lowercase package suffix. Use only public repository names. The index lists the most recently published stable package and any newer pre-release. The download tables skip drafts, empty files and releases without a matching package.

Run `python3 -m unittest` and `python3 update.py` from the repository root with GitHub CLI authenticated. GitHub Actions refreshes the index daily, on catalog changes and on release events here. Use **Actions → Update PS Vita downloads → Run workflow** to refresh immediately.

## Binary-only projects

Keep source checkouts and staging files outside this repository. Choose a public slug and a tag of the form `category/slug/version`. Use `plugins`, `tools` or `ports` and a lowercase slug with words separated by hyphens. The slug becomes the displayed project name.

Review each package and the public release notes for private URLs, build paths, credentials, source files and third-party data. Include installation steps, dependencies and applicable license notices. Use explicit filenames and create a draft first.

```sh
cd /path/to/reviewed-packages
shasum -a 256 example.vpk > SHA256SUMS.txt
gh release create tools/example/v1.0.0 \
  --repo robin994/PSVita-Releases --target main --draft --latest=false \
  --title "Example 1.0.0" --notes-file notes.md \
  example.vpk SHA256SUMS.txt
```

Check the draft on GitHub, mark experimental builds as pre-releases and publish when ready. The tag points to the catalog commit. GitHub-generated source archives contain only the catalog. No access token for a private source repository is needed.

Supported main downloads include VPK, ZIP, SKPRX or SUPRX plugins, 7z, EXE, DMG and tar.gz files. Checksums and other attachments remain available through the version link.

## Relinking private port releases

A link to a private upstream asset requires access to that repository. Use a separate release here for the reviewed VPK and setup tools. Never save signed redirect URLs or credentials in the index. While this hub is private, its own downloads require access to this hub.

If a private release already exists, use GitHub CLI from an empty staging directory outside the checkout. Set the variables locally to the exact upstream repository, tag and asset names.

```sh
gh release download "$SOURCE_TAG" --repo "$SOURCE_REPO" --pattern "$VPK_NAME" --pattern "$TOOL_NAME"
```

Check the files against the upstream checksums, then follow the draft procedure above with both filenames. Use a tag such as `ports/tekken-tag-native/v0.1.0` for Tekken. A published release with a VPK replaces the pending row automatically. Package companion tools as ZIP files and verify the guide before publication. Update the preview wording when the first build ships.

## Development status and web catalogs

Edit `STATUS` in `update.py` to set Ongoing, Completed or Discontinued independently of stable and pre-release channels. Unlisted projects show a dash. The two NeoVitaDB environments in `CATALOGS` link directly to GitHub Pages and do not require a downloadable release.

## Icons and changelogs

Add a square PNG or SVG under `icons/` using the public repository name or hosted slug as its filename. The README displays it at 28 × 28 pixels. The two catalogs use their shared site favicon. FlashVita and Vita Display Calibration use custom symbols.

The generator includes all published GitHub release notes, including pre-releases and versions without packages. Drafts are excluded. Edit the original release to correct its notes. The download tables still require a matching package.
