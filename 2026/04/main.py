import fileinput

with fileinput.input() as f:
    barcodes = [line.strip() for line in f]


def can_reconstruct_barcode(barcode, instr_length) -> bool:
    buckets = {}
    for i, c in enumerate(barcode):
        if c == "?":
            continue
        position = i % instr_length
        if position in buckets and buckets[position] != c:
            return False
        buckets[position] = c
    return True


def smallest_instruction_length(barcode):
    for instr_length in range(1, len(barcode) + 1):
        if can_reconstruct_barcode(barcode, instr_length):
            return instr_length
    assert False


print("Task 1:", sum(smallest_instruction_length(barcode) for barcode in barcodes))
print("Task 2:", smallest_instruction_length("".join(barcodes)))
