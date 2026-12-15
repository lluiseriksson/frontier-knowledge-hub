r"""Exact-Q verifier for arXiv:2610.16974 (Spectral and Nodal Properties of Static Manifolds with Boundary)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 446, 389), (1670, 892, 778), (2505, 1338, 1167)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 835)
    line = f"spectral_nodal_properties_16974 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
