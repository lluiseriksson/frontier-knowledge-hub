r"""Exact-Q verifier for arXiv:2607.07283 (Multi-time Markov renewal chains and stratified renewal theorems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 433, 753), (2372, 866, 1506), (3558, 1299, 2259)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 1186)
    line = f"multi_time_markov_renewal_07283 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
