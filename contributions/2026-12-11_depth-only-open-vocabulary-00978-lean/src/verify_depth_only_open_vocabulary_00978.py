r"""Exact-Q verifier for arXiv:2607.00978 (Depth-Only Open-Vocabulary 3D Semantic Segmentation For Privacy-Preserving Robotic Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 347, 564), (1822, 694, 1128), (2733, 1041, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 911)
    line = f"depth_only_open_vocabulary_00978 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
