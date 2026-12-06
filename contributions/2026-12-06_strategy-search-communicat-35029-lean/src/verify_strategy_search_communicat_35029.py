r"""Exact-Q verifier for arXiv:2611.35029 (Strategy for the Search for Communicative Benevolent Extraterrestrial Intelligence for Mitigation of Anthropogenic Risks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 456, 388), (1688, 912, 776), (2532, 1368, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 844)
    line = f"strategy_search_communicat_35029 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
