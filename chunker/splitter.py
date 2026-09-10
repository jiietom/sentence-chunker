'''Split long text into overlapping chunks on sentence boundaries.'''

from __future__ import annotations

import re

_SENTENCE_BREAK = re.compile(r'(?<=[.!?])\s+')


def split_sentences(text: str) -> list[str]:
    '''Return stripped sentences while preserving terminal punctuation.'''
    text = text.strip()
    if not text:
        return []
    sentences: list[str] = []
    start = 0
    for match in _SENTENCE_BREAK.finditer(text):
        end = match.end()
        sentence = text[start:end].strip()
        if sentence:
            sentences.append(sentence)
        start = end
    tail = text[start:].strip()
    if tail:
        sentences.append(tail)
    return sentences


def _validate(size: int, overlap: int) -> None:
    if size <= 0:
        raise ValueError('size must be greater than zero')
    if overlap < 0:
        raise ValueError('overlap must not be negative')
    if overlap >= size:
        raise ValueError('overlap must be smaller than size')


def _overlap_tail(text: str, limit: int) -> str:
    if limit <= 0 or not text:
        return ''
    tail = text[-limit:]
    space = tail.find(' ')
    if space >= 0:
        tail = tail[space + 1:]
    return tail.strip()


def _hard_split(sentence: str, size: int, overlap: int) -> list[str]:
    pieces: list[str] = []
    start = 0
    while start < len(sentence):
        end = min(start + size, len(sentence))
        piece = sentence[start:end].strip()
        if piece:
            pieces.append(piece)
        if end == len(sentence):
            break
        next_start = end - overlap
        start = next_start if next_start > start else end
    return pieces


def chunk_text(text: str, size: int = 1200, overlap: int = 150) -> list[str]:
    '''Split text into sentence-aware chunks up to size characters.'''
    _validate(size, overlap)
    sentences = split_sentences(text)
    if not sentences:
        return []

    chunks: list[str] = []
    current = ''
    index = 0
    while index < len(sentences):
        sentence = sentences[index]
        if len(sentence) > size:
            if current:
                chunks.append(current)
                current = ''
            chunks.extend(_hard_split(sentence, size, overlap))
            index += 1
            continue

        candidate = sentence if not current else f'{current} {sentence}'
        if len(candidate) <= size:
            current = candidate
            index += 1
            continue

        chunks.append(current)
        tail = _overlap_tail(current, overlap)
        with_tail = f'{tail} {sentence}'.strip() if tail else sentence
        current = with_tail if len(with_tail) <= size else sentence
        index += 1

    if current:
        chunks.append(current)
    return chunks
