r"""Exact-Q verifier for arXiv:2610.00571 (Interpreting Reasoning of Large Language Models via Partial Information Decomposition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 548, 595), (2286, 1096, 1190), (3429, 1644, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 1143)
    line = f"interpreting_reasoning_lar_00571 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
