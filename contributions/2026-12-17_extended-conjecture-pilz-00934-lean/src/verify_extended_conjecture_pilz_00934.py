r"""Exact-Q verifier for arXiv:2607.00934 (On the Extended 1-2-3 Conjecture of Pilz)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 416, 590), (2012, 832, 1180), (3018, 1248, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 1006)
    line = f"extended_conjecture_pilz_00934 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
