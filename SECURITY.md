# Reporting a concern

This profile contains public demonstrations and links to separate projects. Its fictional examples are for learning. Use only the sample data when reproducing a problem.

If a link, asset or example exposes information or behaves unexpectedly, use [private vulnerability reporting](https://github.com/dkupratis-debug/dkupratis-debug/security/advisories/new). For a specific project, use the reporting channel in that repository’s security policy.

Share the affected page or commit and a short description. Avoid copying any sensitive text into the report. Never put credentials, customer data or internal screenshots in public issues or pull requests.

## Check profile changes

Run `python -B -m unittest discover -s .github/scripts` from this repository. The tests check local assets, inline links, SVG structure, follow instructions and the private reporting link. Review external destinations separately.

The contribution workflow checks both generated SVGs before upload and again in the publishing job using a fresh checkout of the validator. Unexpected files or unsupported SVG features stop publication. Review generator changes before adjusting the allowed format. These checks are specific to this artwork.
