# Maintaining the index

## Public projects

Add a row to `projects.json` with the category, public repository name under robin994 and its display name, description and lowercase package suffix. Use only public repository names. The index lists the most recently published stable package and any newer pre-release. Drafts, empty files and releases without a matching package are skipped.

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
