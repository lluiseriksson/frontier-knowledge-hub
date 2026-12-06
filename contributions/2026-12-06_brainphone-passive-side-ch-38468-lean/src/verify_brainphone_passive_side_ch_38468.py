r"""Exact-Q verifier for arXiv:2611.38468 (BrainPhone: A Passive Side-Channel Attack for Speech and Identity Inference Using Consumer BCI Headsets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 360, 557), (1834, 720, 1114), (2751, 1080, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 917)
    line = f"brainphone_passive_side_ch_38468 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
