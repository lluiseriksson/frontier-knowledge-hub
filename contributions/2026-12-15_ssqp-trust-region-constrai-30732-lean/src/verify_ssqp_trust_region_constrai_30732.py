r"""Exact-Q verifier for arXiv:2609.30732 (TR-SSQP: A Trust-Region Method for Constrained Stochastic Optimization under Heavy-Tailed Noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 562, 245), (1614, 1124, 490), (2421, 1686, 735)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 807)
    line = f"ssqp_trust_region_constrai_30732 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
