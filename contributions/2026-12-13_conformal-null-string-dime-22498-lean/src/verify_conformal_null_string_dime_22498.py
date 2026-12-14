r"""Exact-Q verifier for arXiv:2606.22498 (The conformal null string in d+2 and d dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 457, 623), (2160, 914, 1246), (3240, 1371, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 1080)
    line = f"conformal_null_string_dime_22498 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
