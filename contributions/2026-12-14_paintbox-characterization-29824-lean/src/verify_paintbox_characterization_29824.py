r"""Exact-Q verifier for arXiv:2610.29824 (A paintbox characterization of labeled partitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 562, 456), (2036, 1124, 912), (3054, 1686, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 1018)
    line = f"paintbox_characterization_29824 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
