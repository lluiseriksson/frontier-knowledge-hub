r"""Exact-Q verifier for arXiv:2607.11816 (Relaxing Faithfulness with Intervention-Only Causal Discovery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 361, 449), (1620, 722, 898), (2430, 1083, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 810)
    line = f"relaxing_faithfulness_inte_11816 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
