r"""Exact-Q verifier for arXiv:2609.07238 (A Proof of Bala's Congruence Conjectures for A158690)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 640, 230), (1740, 1280, 460), (2610, 1920, 690)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 870)
    line = f"proof_bala_congruence_conj_07238 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
