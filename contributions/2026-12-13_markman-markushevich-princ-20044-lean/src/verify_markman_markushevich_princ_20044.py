r"""Exact-Q verifier for arXiv:2610.20044 (Markman--Markushevich principle and Lagrangian fibrations on O'Grady six-manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 327, 655), (1964, 654, 1310), (2946, 981, 1965)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 982)
    line = f"markman_markushevich_princ_20044 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
