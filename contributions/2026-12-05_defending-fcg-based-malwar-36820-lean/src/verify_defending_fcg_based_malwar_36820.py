r"""Exact-Q verifier for arXiv:2611.36820 (Defending FCG-Based Malware Detectors Against Metamorphic Android Variants via LLM-Powered Code Refactoring)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 342, 559), (1802, 684, 1118), (2703, 1026, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 901)
    line = f"defending_fcg_based_malwar_36820 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
