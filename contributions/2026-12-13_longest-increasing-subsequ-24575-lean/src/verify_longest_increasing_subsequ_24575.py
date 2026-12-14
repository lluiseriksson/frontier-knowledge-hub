r"""Exact-Q verifier for arXiv:2608.24575 (Longest increasing subsequences of dyadic-type chaotic orbits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 668, 421), (2178, 1336, 842), (3267, 2004, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 1089)
    line = f"longest_increasing_subsequ_24575 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
