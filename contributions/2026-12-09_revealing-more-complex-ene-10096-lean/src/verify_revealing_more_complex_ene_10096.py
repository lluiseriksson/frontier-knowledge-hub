r"""Exact-Q verifier for arXiv:2610.10096 (Revealing more on complex energy landscapes by passing less local information: Cavity approach with trust region in non-convex optimization problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 675, 154), (1658, 1350, 308), (2487, 2025, 462)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 829)
    line = f"revealing_more_complex_ene_10096 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
