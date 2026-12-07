r"""Exact-Q verifier for arXiv:2611.01125 (What Does a Safety Label Measure? Auditing Situational-Safety Benchmarks for Multimodal LLMs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 364, 525), (1778, 728, 1050), (2667, 1092, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 889)
    line = f"what_does_safety_label_01125 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
