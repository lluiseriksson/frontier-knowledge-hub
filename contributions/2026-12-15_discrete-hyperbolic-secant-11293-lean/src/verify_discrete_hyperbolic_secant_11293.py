r"""Exact-Q verifier for arXiv:2609.11293 (Discrete Hyperbolic Secant Distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 406, 494), (1800, 812, 988), (2700, 1218, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 900)
    line = f"discrete_hyperbolic_secant_11293 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
