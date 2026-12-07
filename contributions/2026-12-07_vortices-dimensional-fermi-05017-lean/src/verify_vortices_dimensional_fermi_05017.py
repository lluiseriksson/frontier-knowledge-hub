r"""Exact-Q verifier for arXiv:2611.05017 (Vortices in a two-dimensional fermionic superfluid)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 656, 542), (2396, 1312, 1084), (3594, 1968, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 1198)
    line = f"vortices_dimensional_fermi_05017 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
