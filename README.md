# apkg-collection-test

[![roundtrip](https://github.com/cidrblock/apkg-collection-test/actions/workflows/roundtrip.yml/badge.svg)](https://github.com/cidrblock/apkg-collection-test/actions/workflows/roundtrip.yml)

A small collection, `cidrblock.apkg_demo`, that shows the
[apkg](https://github.com/cidrblock/apkg) round trip: publish a collection,
then install it with **every dependency it has**, collection and Python,
in one step.

- It depends on **ansible.utils** from Galaxy (`galaxy.yml`), which needs
  the **netaddr** Python package.
- Its own filter, `cidrblock.apkg_demo.pick`, needs the **jmespath** Python
  package (`requirements.txt`).

## Publish

From this directory, to your OCI registry, to Galaxy or Automation Hub, or
both:

```sh
apkg publish --registry quay.io/YOUR_USER                # OCI artifact for the Automation Portal
apkg publish --server galaxy                             # galaxy.ansible.com (needs your namespace)
apkg publish --server automation_hub                     # any [galaxy_server.NAME] in ansible.cfg
apkg publish --server galaxy --registry quay.io/YOUR_USER   # both
```

Publishing to Galaxy needs a namespace you own: change `namespace` in
`galaxy.yml` first.

## Install

```sh
apkg install quay.io/YOUR_USER/collections/cidrblock/apkg_demo:1.0.0 --venv .venv
```

apkg pulls `cidrblock.apkg_demo` from the registry, finds `ansible.utils`
on Galaxy, checks both downloads, and installs both collections,
`jmespath`, `netaddr` and ansible-core into `.venv` in one uv run. Then:

```sh
.venv/bin/ansible-playbook tests/roundtrip.yml
```

## CI

[`roundtrip.yml`](.github/workflows/roundtrip.yml) does all of that against
a throwaway local registry on every push: publish, install into a fresh
venv, check the Python packages, run the playbook.

## License

[MIT](LICENSE)
