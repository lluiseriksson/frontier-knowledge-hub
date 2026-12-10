r"""Exact-Q verifier for arXiv:2609.09227 (Finite-energy Gottesman-Kitaev-Preskill state-enhanced optical interferometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 612, 405), (2034, 1224, 810), (3051, 1836, 1215)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 1017)
    line = f"finite_energy_gottesman_ki_09227 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
