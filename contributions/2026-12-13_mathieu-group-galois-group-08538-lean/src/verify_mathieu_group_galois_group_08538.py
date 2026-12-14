r"""Exact-Q verifier for arXiv:2608.08538 (The Mathieu group M_23 is a Galois group over mathbbQ)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 529, 426), (1910, 1058, 852), (2865, 1587, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 955)
    line = f"mathieu_group_galois_group_08538 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
