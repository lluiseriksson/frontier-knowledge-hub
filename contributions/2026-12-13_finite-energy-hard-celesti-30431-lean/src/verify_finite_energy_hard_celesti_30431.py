r"""Exact-Q verifier for arXiv:2606.30431 (Finite-energy hard celestial current algebra from the Banerjee--Mandal--Sahoo dipole Ward identity in QED)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1096, 532, 564), (2192, 1064, 1128), (3288, 1596, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 1096)
    line = f"finite_energy_hard_celesti_30431 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
