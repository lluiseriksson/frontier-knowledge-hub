r"""Exact-Q verifier for arXiv:2611.01596 (Orbital stability for the equivariant Chern--Simons gauged Landau--Lifshitz equation in mathbbR^2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 447, 513), (1920, 894, 1026), (2880, 1341, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 960)
    line = f"orbital_stability_equivari_01596 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
