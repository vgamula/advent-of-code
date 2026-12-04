import fileinput
import re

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


def restore_instruction(barcode):
    filled_positions = list(re.finditer(r"[roygbv]", barcode))
    if not filled_positions:
        return "r"
    max_instruction_length = filled_positions[-1].start() - (start_idx := filled_positions[0].start()) + 1
    for instr_length in range(1, max_instruction_length + 1):
        if can_reconstruct_barcode(barcode, instr_length):
            return barcode[start_idx : start_idx + instr_length]
    assert False


print("Task 1:", sum(len(restore_instruction(barcode)) for barcode in barcodes))
print("Task 2:", len(restore_instruction("".join(barcodes))))
