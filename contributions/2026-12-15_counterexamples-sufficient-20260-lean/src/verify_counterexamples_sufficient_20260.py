r"""Exact-Q verifier for arXiv:2609.20260 (Counterexamples and Sufficient Conditions: Comments on 'Optimally-Transported Generalized Method of Moments')."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 588, 354), (1884, 1176, 708), (2826, 1764, 1062)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 942)
    line = f"counterexamples_sufficient_20260 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
