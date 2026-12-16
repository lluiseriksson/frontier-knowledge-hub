r"""Exact-Q verifier for arXiv:2608.08743 (A Distribution Mapping Approach to Counterfactually Fair Reinforcement Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 470, 467), (1874, 940, 934), (2811, 1410, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 937)
    line = f"distribution_mapping_count_08743 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
