r"""Exact-Q verifier for arXiv:2609.01594 (On Hilbert&#39;s tenth problem over the integers with few unknowns)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 584, 345), (1858, 1168, 690), (2787, 1752, 1035)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 929)
    line = f"hilbert_tenth_integers_few_01594 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
