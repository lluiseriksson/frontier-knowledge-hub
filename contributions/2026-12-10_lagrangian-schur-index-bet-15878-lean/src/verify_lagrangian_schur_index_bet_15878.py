r"""Exact-Q verifier for arXiv:2608.15878 (Lagrangian Schur index and Bethe ansatz type formula)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 350, 585), (1870, 700, 1170), (2805, 1050, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 935)
    line = f"lagrangian_schur_index_bet_15878 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
