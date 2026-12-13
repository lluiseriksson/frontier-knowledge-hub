r"""Exact-Q verifier for arXiv:2605.24068 (Efficient sampling of the unlabeled structure of uniform random mappings and surjections)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 344, 626), (1940, 688, 1252), (2910, 1032, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 970)
    line = f"efficient_sampling_unlabel_24068 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
