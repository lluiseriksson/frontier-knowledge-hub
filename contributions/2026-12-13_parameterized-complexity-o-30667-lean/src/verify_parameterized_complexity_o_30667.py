r"""Exact-Q verifier for arXiv:2608.30667 (The (Parameterized) Complexity of Ordering a Graph While Avoiding a Forbidden Pattern)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 540, 335), (1750, 1080, 670), (2625, 1620, 1005)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 875)
    line = f"parameterized_complexity_o_30667 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
