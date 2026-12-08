test_barcodes: list[str] = list(
    """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???""".split()
)

test_barcode_part_2: list[str] = list(
    """rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r""".split()
)


def count_instruction(barcode: str) -> int:
    length = 1
    while length <= len(barcode):
        buckets = {}
        valid = True
        for idx, letter in enumerate(barcode):
            if letter == "?":
                continue
            bucket = idx % length
            if bucket in buckets and buckets[bucket] != letter:
                valid = False
                break
            elif bucket in buckets:
                continue

            buckets[bucket] = letter

        if valid:
            break
        length += 1

    return length


def count_instructions(barcodes: list[str]) -> list[int]:
    results = []
    for barcode in barcodes:
        results.append(count_instruction(barcode))

    return results


instructions = count_instructions(test_barcodes)
assert instructions == [3, 2, 5, 4, 1, 1], instructions
assert sum(instructions) == 16

with open("04_input") as f:
    barcodes = f.read().split()

instructions = count_instructions(barcodes)
assert sum(instructions) == 8046

instructions = count_instruction("".join(test_barcode_part_2))
assert instructions == 16

instructions = count_instruction("".join(barcodes))
assert instructions == 1855
