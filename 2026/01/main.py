import fileinput
import math
from collections import Counter

with fileinput.input() as f:
    counter = Counter([int(line.strip()) for line in f])

most_common = [x[0] for x in counter.most_common(3)]
least_common = [x[0] for x in counter.most_common()[-3:]]

print(math.prod(most_common))
print(math.prod(least_common))
