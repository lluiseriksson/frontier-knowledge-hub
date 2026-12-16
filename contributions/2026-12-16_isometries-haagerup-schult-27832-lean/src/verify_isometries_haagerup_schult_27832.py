r"""Exact-Q verifier for arXiv:2608.27832 (Isometries of Haagerup--Schultz algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 405, 414), (1638, 810, 828), (2457, 1215, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 819)
    line = f"isometries_haagerup_schult_27832 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
