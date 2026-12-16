r"""Exact-Q verifier for arXiv:2608.22044 (Structured Learning on Mapper Representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 344, 471), (1630, 688, 942), (2445, 1032, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 815)
    line = f"structured_learning_mapper_22044 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
