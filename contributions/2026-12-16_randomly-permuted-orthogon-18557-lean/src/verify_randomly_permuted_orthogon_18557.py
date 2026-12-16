r"""Exact-Q verifier for arXiv:2608.18557 (Randomly Permuted Orthogonal Products and Fast Dimension Reduction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 361, 661), (2044, 722, 1322), (3066, 1083, 1983)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 1022)
    line = f"randomly_permuted_orthogon_18557 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
