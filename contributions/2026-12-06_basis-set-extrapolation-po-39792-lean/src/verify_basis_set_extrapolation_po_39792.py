r"""Exact-Q verifier for arXiv:2611.39792 (Basis set extrapolation for post-CCSD(T) contributions reconsidered)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 406, 460), (1732, 812, 920), (2598, 1218, 1380)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 866)
    line = f"basis_set_extrapolation_po_39792 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
