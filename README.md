# link-medic

[![CI](https://github.com/Avapage/link-medic/actions/workflows/ci.yml/badge.svg)](https://github.com/Avapage/link-medic/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/Avapage/link-medic)](https://github.com/Avapage/link-medic/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.10%2B-blue.svg)](pyproject.toml)
[![Scope](https://img.shields.io/badge/scope-markdown%20local%20links-green)](https://github.com/Avapage/link-medic)

**Broken doc links, found before your readers find them.** link-medic scans every markdown file in a folder and reports relative links and images whose files do not exist, with file and line numbers.

## Use

```bash
link-medic .              # scan the current folder
link-medic docs --json    # machine readable
```

Example:

```text
docs/guide.md:14 -> images/setup.png (missing)
Scanned 42 markdown files, 1 broken local links
```

Remote links and anchors are ignored on purpose: this is the fast,
offline check for the links you control, the ones that break when a
file gets renamed. Run it in CI and a renamed page can never silently
break your docs again.

## Install

```bash
pip install git+https://github.com/Avapage/link-medic
```

Or download the wheel from the [latest release](https://github.com/Avapage/link-medic/releases).

Standard library only. No network, no token, read-only.

## License

MIT
