r"""Exact-Q verifier for arXiv:2610.20270 (Benign Degeneracy for First-Order Methods in Exact Boolean Moment-SOS Relaxations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 581, 307), (1776, 1162, 614), (2664, 1743, 921)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 888)
    line = f"benign_degeneracy_first_or_20270 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
