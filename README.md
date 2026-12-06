# Your Cat Name and Why It Is Called That — make.fun Entry

A minimal Python 3 (standard library only) [make.fun](https://make.fun) competition entry for **Your Cat Name and Why It Is Called That**.

## Entry

> Her Majesty, because she was born bald and wrinkled and has been disappointed in us ever since.

## Behavior

Running `main.py`:

- Reads the output directory from the `MAKEFUN_OUTPUT_DIR` environment variable, defaulting to `/output` when unset.
- Creates the output directory if it does not already exist.
- Writes the single-line entry text (with no trailing newline) to `<output_dir>/entry.txt` with file mode `0644`.
- Exits with status code `0`.

## Usage

```bash
python3 main.py
```

Or with a custom output directory:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/cn-out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
