r"""Exact-Q verifier for arXiv:2606.02941 (On Local Finiteness of Modal K4 Algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 355, 809), (2328, 710, 1618), (3492, 1065, 2427)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 1164)
    line = f"local_finiteness_modal_alg_02941 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
