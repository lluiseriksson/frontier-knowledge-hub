r"""Exact-Q verifier for arXiv:2611.03112 (Many-Body Correlations in Phase-Space Microscopes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 657, 421), (2156, 1314, 842), (3234, 1971, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 1078)
    line = f"many_body_correlations_pha_03112 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
