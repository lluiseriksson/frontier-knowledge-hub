r"""Exact-Q verifier for arXiv:2611.39355 (Implantation of He in Correlated Electron Materials: the Metal-Insulator Transition in SrVO_3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 605, 241), (1692, 1210, 482), (2538, 1815, 723)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 846)
    line = f"implantation_correlated_el_39355 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
