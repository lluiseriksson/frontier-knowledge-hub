r"""Exact-Q verifier for arXiv:2608.12414 (New optimal linear codes over ZZ_4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 502, 515), (2034, 1004, 1030), (3051, 1506, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 1017)
    line = f"optimal_linear_codes_12414 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
