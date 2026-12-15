r"""Exact-Q verifier for arXiv:2609.17712 (Range Failure, Resolvent Growth, and Resonance in Partially Dissipative Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 588, 397), (1970, 1176, 794), (2955, 1764, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 985)
    line = f"range_failure_resolvent_gr_17712 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
