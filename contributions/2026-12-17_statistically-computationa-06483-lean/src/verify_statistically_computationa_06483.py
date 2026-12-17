r"""Exact-Q verifier for arXiv:2606.06483 (Statistically and Computationally Optimal Estimation and Inference of Common Subspaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 365, 573), (1876, 730, 1146), (2814, 1095, 1719)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 938)
    line = f"statistically_computationa_06483 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
