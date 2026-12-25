# sentence-chunker

Split long notes into sentence-aware chunks with a controlled character overlap. Useful for retrieval pipelines, prompt assembly, and any workflow that needs bounded text windows without cutting sentences in the middle.

## Quick start

```sh
git clone https://github.com/jiietom/sentence-chunker.git
cd sentence-chunker
python -m chunker.cli notes.txt --size 1200 --overlap 150
```

The CLI prints chunks with separators:

```text
--- chunk 1 ---
First sentence. Second sentence.

--- chunk 2 ---
Second sentence. Third sentence.
```

For machine-readable output:

```sh
python -m chunker.cli notes.txt --size 800 --overlap 100 --json
```

```json
{
  "chunks": ["First sentence. Second sentence."],
  "count": 1,
  "size": 800,
  "overlap": 100
}
```

## How it works

- Text is split after `.`, `!`, or `?` when followed by whitespace.
- Sentences are packed until the next one would exceed `--size`.
- A new chunk starts with a tail from the previous chunk, trimmed to a word boundary.
- Sentences longer than `--size` are hard-split into windows with the same overlap.
- Empty input returns an empty chunk list.

## Options

| Flag | Default | Purpose |
| --- | --- | --- |
| `path` | required | Input file; use `-` to read standard input |
| `--size` | `1200` | Maximum characters per chunk |
| `--overlap` | `150` | Characters repeated from the previous chunk |
| `--json` | off | Print JSON with chunks and metadata |
| `--stats` | off | Write chunk and character totals to stderr |

`--overlap` must be smaller than `--size`. Invalid values exit with status `2`.

## Project layout

```text
chunker/
  cli.py        command line entry point
  splitter.py   sentence splitting and chunk assembly
tests/
  test_cli.py
  test_splitter.py
```

## Development and tests

Run the standard-library test suite:

```sh
python -m unittest discover -s tests -v
```

Check that modules compile:

```sh
python -m py_compile chunker/*.py tests/*.py
```

## Limitations

The splitter uses punctuation and whitespace rather than a language model. Abbreviations such as `Dr.` can be treated as sentence boundaries. Input is decoded as UTF-8. Output is plain text or JSON; no files are written.

Overlap tails are trimmed at the first space so chunks do not start mid-word; if the tail plus the next sentence exceeds the size limit, the tail is dropped.
