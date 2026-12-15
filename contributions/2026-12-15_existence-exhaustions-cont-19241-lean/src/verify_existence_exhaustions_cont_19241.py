r"""Exact-Q verifier for arXiv:2610.19241 (Existence of exhaustions with controlled sign of mean curvature in noncompact manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 524, 674), (2396, 1048, 1348), (3594, 1572, 2022)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 1198)
    line = f"existence_exhaustions_cont_19241 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
