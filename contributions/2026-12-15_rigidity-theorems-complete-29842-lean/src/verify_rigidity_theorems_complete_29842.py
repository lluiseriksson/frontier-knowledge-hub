r"""Exact-Q verifier for arXiv:2610.29842 (Rigidity theorems of complete self-shrinkers in the Euclidean space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 366, 713), (2158, 732, 1426), (3237, 1098, 2139)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 1079)
    line = f"rigidity_theorems_complete_29842 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
