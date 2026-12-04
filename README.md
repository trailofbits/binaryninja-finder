# binaryninja-finder

Finds a local Binary Ninja installation so you can `import binaryninja` in Python. Running outside the GUI requires a [license that supports headless use](https://docs.binary.ninja/dev/batch.html).

## Usage

Add it to a project.

```console
uv add binaryninja-finder
```

Try it without adding a project dependency.

```console
uv run --with binaryninja-finder python -c 'import binaryninja; print(binaryninja.core_version())'
```

For a standalone script that imports `binaryninja`, add the dependency directly to the script.

```console
uv add --script example.py binaryninja-finder
uv run --script example.py
```

## Configuration

- Set `BN_INSTALL_DIR` to your Binary Ninja installation path if automatic discovery misses it.
- Set `BN_USER_DIRECTORY` if you use a custom Binary Ninja settings directory.

[MIT License](LICENSE)
