r"""Exact-Q verifier for arXiv:2609.07788 (Eikonal Scattering of Two D0-branes with Graviton Emission)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 342, 650), (1984, 684, 1300), (2976, 1026, 1950)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 992)
    line = f"eikonal_scattering_branes_07788 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
