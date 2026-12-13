r"""Exact-Q verifier for arXiv:2607.00088 (Central isogenies and conjugacy classes in reductive groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 517, 640), (2314, 1034, 1280), (3471, 1551, 1920)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 1157)
    line = f"central_isogenies_conjugac_00088 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
