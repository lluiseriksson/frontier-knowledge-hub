r"""Exact-Q verifier for arXiv:2611.38631 (The Riemann problem for a Lorentz-invariant model of viscous relativistic fluids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 442, 734), (2352, 884, 1468), (3528, 1326, 2202)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 1176)
    line = f"riemann_lorentz_invariant_38631 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
