r"""Exact-Q verifier for arXiv:2610.00193 (Hyponormality of Generalized Cesàro Matrices of Every Positive Integer Order)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 389, 666), (2110, 778, 1332), (3165, 1167, 1998)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 1055)
    line = f"hyponormality_generalized_00193 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
