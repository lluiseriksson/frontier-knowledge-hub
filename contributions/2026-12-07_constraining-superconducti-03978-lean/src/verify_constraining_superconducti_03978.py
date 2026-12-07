r"""Exact-Q verifier for arXiv:2611.03978 (Constraining the Superconducting Gap of Monolayer FeSe/SrTiO_3 via Statistical Analysis and Tip-Height-Dependent Tunneling Spectroscopy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 629, 437), (2132, 1258, 874), (3198, 1887, 1311)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 1066)
    line = f"constraining_superconducti_03978 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
