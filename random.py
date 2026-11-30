def fingerprint(image):
    """Identical images always get the same fingerprint."""
    return hashlib.md5(image.tobytes()).hexdigest()

# Also in validation or test: drop every copy
if key in val_prints or key in test_prints:
    removed['also in val/test'] += len(copies)
    continue