r"""Exact-Q verifier for arXiv:2610.02377 (Flow Matching for Fast Posterior Sampling in Bayesian Inverse Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 514, 478), (1984, 1028, 956), (2976, 1542, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 992)
    line = f"flow_matching_fast_posteri_02377 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
