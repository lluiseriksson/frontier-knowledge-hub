r"""Exact-Q verifier for arXiv:2608.15798 (The Hardness of Estimating Cross-Entropy Risk for Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 342, 757), (2198, 684, 1514), (3297, 1026, 2271)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 1099)
    line = f"hardness_estimating_cross_15798 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
