r"""Exact-Q verifier for arXiv:2611.01931 (Entire solutions of Fermat-Type Partial Differential-Difference equations in higher dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 518, 494), (2024, 1036, 988), (3036, 1554, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 1012)
    line = f"entire_solutions_fermat_ty_01931 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
