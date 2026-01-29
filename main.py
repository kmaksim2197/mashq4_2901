def only_in_first(s1, s2, s3):
    return s1 - s2 - s3

def symmetric_difference_sorted(s1, s2):
    return sorted(s1 ^ s2)

def find_duplicates(lst):
    seen = set()
    dup = set()
    for x in lst:
        if x in seen:
            dup.add(x)
        else:
            seen.add(x)
    return dup

def unique_words_sorted(text):
    words = set(text.lower().split())
    return set(sorted(words))

def difference_between_lists(l1, l2):
    return set(l1) - set(l2)

def even_square_set(s):
    return {x * x for x in s if (x * x) % 2 == 0}

def filter_in_range(s, min_val, max_val):
    return {x for x in s if min_val <= x <= max_val}
