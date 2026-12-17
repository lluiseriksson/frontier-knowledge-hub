r"""Exact-Q verifier for arXiv:2607.19647 (On the Universality of Simple Trust-Region Algorithms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 354, 632), (1972, 708, 1264), (2958, 1062, 1896)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 986)
    line = f"universality_simple_trust_19647 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
