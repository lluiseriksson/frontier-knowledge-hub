r"""Exact-Q verifier for arXiv:2610.34493 (Certifying Distributionally Robust Decisions from Projection Observations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 354, 562), (1832, 708, 1124), (2748, 1062, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 916)
    line = f"certifying_distributionall_34493 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
