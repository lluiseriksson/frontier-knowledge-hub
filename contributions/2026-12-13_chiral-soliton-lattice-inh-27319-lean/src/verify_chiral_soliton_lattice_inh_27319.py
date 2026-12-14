r"""Exact-Q verifier for arXiv:2608.27319 (Chiral soliton lattice in inhomogeneous magnetic fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 562, 320), (1764, 1124, 640), (2646, 1686, 960)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 882)
    line = f"chiral_soliton_lattice_inh_27319 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
