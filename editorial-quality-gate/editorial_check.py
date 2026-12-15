"""Independent sample: validate a fictional content delivery manifest."""
from collections import Counter


def validate(items, required_formats):
    """Return deterministic errors without network calls or side effects."""
    required = set(required_formats)
    if not required:
        raise ValueError('At least one output format is required')
    errors = []
    seen = Counter()
    by_piece = {}
    for item in items:
        piece = item.get('piece')
        fmt = item.get('format')
        if not isinstance(piece, str) or not piece.strip():
            errors.append('Missing piece identifier')
            continue
        if not isinstance(fmt, str) or fmt not in required:
            errors.append(f'{piece}: unexpected format')
            continue
        seen[(piece, fmt)] += 1
        by_piece.setdefault(piece, set()).add(fmt)
        if item.get('reviewed') is not True:
            errors.append(f'{piece}/{fmt}: review required')
    if not by_piece:
        errors.append('No valid pieces')
    for (piece, fmt), count in sorted(seen.items()):
        if count > 1:
            errors.append(f'{piece}/{fmt}: duplicate')
    for piece, formats in sorted(by_piece.items()):
        for fmt in sorted(required - formats):
            errors.append(f'{piece}/{fmt}: missing')
    return sorted(errors)


if __name__ == '__main__':
    batch = [
        {'piece': 'demo-01', 'format': 'square', 'reviewed': True},
        {'piece': 'demo-01', 'format': 'portrait', 'reviewed': False},
    ]
    print(validate(batch, {'square', 'portrait'}))
