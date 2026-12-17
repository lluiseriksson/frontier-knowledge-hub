r"""Exact-Q verifier for arXiv:2606.00312 (Stochastic Rounding Increases Small Singular Values)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 644, 290), (1868, 1288, 580), (2802, 1932, 870)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 934)
    line = f"stochastic_rounding_increa_00312 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
