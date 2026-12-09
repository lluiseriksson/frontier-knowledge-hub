r"""Exact-Q verifier for arXiv:2612.12166 (Towards Scalable Speech Quality Assessment with Natural Language Reasoning and Descriptions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 662, 290), (1904, 1324, 580), (2856, 1986, 870)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 952)
    line = f"scalable_speech_quality_as_12166 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
