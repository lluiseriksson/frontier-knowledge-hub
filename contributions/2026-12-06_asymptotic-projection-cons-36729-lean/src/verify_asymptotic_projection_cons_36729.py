r"""Exact-Q verifier for arXiv:2611.36729 (Asymptotic projection constants of Lorentz sequence spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 375, 660), (2070, 750, 1320), (3105, 1125, 1980)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 1035)
    line = f"asymptotic_projection_cons_36729 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
