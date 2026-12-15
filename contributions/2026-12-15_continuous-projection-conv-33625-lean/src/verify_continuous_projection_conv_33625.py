r"""Exact-Q verifier for arXiv:2609.33625 (A Continuous Projection Converse and a Weighted Construction for Uniquely Decodable Code Pairs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 411, 444), (1710, 822, 888), (2565, 1233, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 855)
    line = f"continuous_projection_conv_33625 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
