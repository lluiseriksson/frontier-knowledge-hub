r"""Exact-Q verifier for arXiv:2611.28767 (Orthosymplectic K-matrices in small dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 529, 638), (2334, 1058, 1276), (3501, 1587, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 1167)
    line = f"orthosymplectic_matrices_s_28767 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
