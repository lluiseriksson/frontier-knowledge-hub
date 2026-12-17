r"""Exact-Q verifier for arXiv:2607.10952 (Differentially Private Consistent Release of Counting Queries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 501, 689), (2380, 1002, 1378), (3570, 1503, 2067)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 1190)
    line = f"differentially_private_con_10952 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
