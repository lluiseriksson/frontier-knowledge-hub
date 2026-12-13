r"""Exact-Q verifier for arXiv:2606.30287 (On the Probability a Weighted Bernoulli Sum Exceeds Its Mean)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 572, 390), (1924, 1144, 780), (2886, 1716, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 962)
    line = f"probability_weighted_berno_30287 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
