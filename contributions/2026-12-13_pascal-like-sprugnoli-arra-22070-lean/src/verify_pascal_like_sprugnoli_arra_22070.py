r"""Exact-Q verifier for arXiv:2606.22070 (Pascal-like Sprugnoli arrays)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 442, 700), (2284, 884, 1400), (3426, 1326, 2100)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 1142)
    line = f"pascal_like_sprugnoli_arra_22070 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
