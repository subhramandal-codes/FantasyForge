import random


def combine_parts(prefixes, middles, suffixes):
    prefix = random.choice(prefixes)
    middle = random.choice(middles)
    suffix = random.choice(suffixes)

    return prefix + middle + suffix