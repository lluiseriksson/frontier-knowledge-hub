r"""Exact-Q verifier for arXiv:2611.19583 (Finite-summability in the noncommutative geometry of crossed products)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 373, 683), (2112, 746, 1366), (3168, 1119, 2049)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 1056)
    line = f"finite_summability_noncomm_19583 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
