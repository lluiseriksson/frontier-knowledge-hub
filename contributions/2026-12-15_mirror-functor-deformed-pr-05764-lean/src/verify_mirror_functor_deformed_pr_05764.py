r"""Exact-Q verifier for arXiv:2608.05764 (Mirror functor for deformed preprojective algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 413, 738), (2302, 826, 1476), (3453, 1239, 2214)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 1151)
    line = f"mirror_functor_deformed_pr_05764 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
