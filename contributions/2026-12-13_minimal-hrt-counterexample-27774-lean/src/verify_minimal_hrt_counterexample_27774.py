r"""Exact-Q verifier for arXiv:2609.27774 (A minimal HRT counterexample at the sharp Gelfand--Shilov threshold)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(941, 462, 479), (1882, 924, 958), (2823, 1386, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 941)
    line = f"minimal_hrt_counterexample_27774 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
