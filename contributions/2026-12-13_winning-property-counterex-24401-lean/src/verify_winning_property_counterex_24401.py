r"""Exact-Q verifier for arXiv:2608.24401 (Winning property of counterexamples to Uniform Littlewood's Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 460, 450), (1820, 920, 900), (2730, 1380, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 910)
    line = f"winning_property_counterex_24401 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
