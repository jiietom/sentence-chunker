'''Command line interface for sentence-aware text chunking.'''

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .splitter import chunk_text


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog='chunker', description='Split text into sentence-aware chunks.')
    parser.add_argument('path', help='input file, or - for standard input')
    parser.add_argument('--size', type=int, default=1200, help='maximum characters per chunk')
    parser.add_argument('--overlap', type=int, default=150, help='characters repeated from the previous chunk')
    parser.add_argument('--json', action='store_true', help='print JSON with chunks and metadata')
    parser.add_argument('--stats', action='store_true', help='write chunk totals to stderr')
    return parser


def _read_text(path: str) -> str:
    if path == '-':
        return sys.stdin.read()
    return Path(path).read_text(encoding='utf-8')


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        text = _read_text(args.path)
        chunks = chunk_text(text, size=args.size, overlap=args.overlap)
    except (OSError, ValueError) as exc:
        print(f'chunker: {exc}', file=sys.stderr)
        return 2

    if args.json:
        payload = {
            'chunks': chunks,
            'count': len(chunks),
            'size': args.size,
            'overlap': args.overlap,
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        for number, chunk in enumerate(chunks, 1):
            if number > 1:
                print()
            print(f'--- chunk {number} ---')
            print(chunk)

    if args.stats:
        total = sum(len(chunk) for chunk in chunks)
        print(f'chunks={len(chunks)} characters={total}', file=sys.stderr)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
