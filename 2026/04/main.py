import fileinput
import math
import re
from collections import defaultdict

with fileinput.input() as f:
    barcodes = [line.strip() for line in f]


def compare_barcode_to_candidate_barcode(barcode, candidate_barcode, instr_length) -> bool:
    buckets = defaultdict(set)
    for i in range(len(barcode)):
        bucket = buckets[i % instr_length]
        for c in (barcode[i], candidate_barcode[i]):
            if c == "?":
                continue
            if bucket and c not in bucket:
                return False
            bucket.add(c)
    return True


def restore_instruction(barcode):
    filled_positions = list(re.finditer(r"[roygbv]", barcode))
    if not filled_positions:
        return "r"
    max_instruction_length = filled_positions[-1].start() - filled_positions[0].start() + 1
    for instr_length in range(1, max_instruction_length + 1):
        instruction = barcode[:instr_length]
        multiplier = math.ceil(len(barcode) / instr_length)
        candidate_barcode = (instruction * multiplier)[: len(barcode)]
        if compare_barcode_to_candidate_barcode(barcode, candidate_barcode, instr_length):
            return barcode[:instr_length]
    assert False


print("Task 1:", sum(len(restore_instruction(barcode)) for barcode in barcodes))
print("Task 2:", len(restore_instruction("".join(barcodes))))
