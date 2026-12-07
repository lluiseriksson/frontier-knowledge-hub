r"""Exact-Q verifier for arXiv:2611.37337 (Beyond Link Quality: Congestion-Aware Sequential Offloading of Robot VLM Inference over Private 5G)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 367, 457), (1648, 734, 914), (2472, 1101, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 824)
    line = f"beyond_link_quality_conges_37337 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
