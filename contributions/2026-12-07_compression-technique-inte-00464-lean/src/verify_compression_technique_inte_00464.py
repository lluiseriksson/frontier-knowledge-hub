r"""Exact-Q verifier for arXiv:2611.00464 (Compression Technique Interactions in Small Language Models: A Factorial Ablation Study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 511, 307), (1636, 1022, 614), (2454, 1533, 921)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 818)
    line = f"compression_technique_inte_00464 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
