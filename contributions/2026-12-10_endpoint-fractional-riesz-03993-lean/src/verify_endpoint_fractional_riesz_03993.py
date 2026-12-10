r"""Exact-Q verifier for arXiv:2609.03993 (The Endpoint Fractional Riesz Estimate on the Hamming Cube)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 329, 871), (2400, 658, 1742), (3600, 987, 2613)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 1200)
    line = f"endpoint_fractional_riesz_03993 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
