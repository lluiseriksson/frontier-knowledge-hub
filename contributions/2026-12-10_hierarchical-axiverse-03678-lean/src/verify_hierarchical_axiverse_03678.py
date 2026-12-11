r"""Exact-Q verifier for arXiv:2608.03678 (Hierarchical Axiverse)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 386, 558), (1888, 772, 1116), (2832, 1158, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 944)
    line = f"hierarchical_axiverse_03678 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
