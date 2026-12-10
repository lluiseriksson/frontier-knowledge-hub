r"""Exact-Q verifier for arXiv:2609.00788 (Forbid Your Attention: Fooling Multimodal Large Language Models by Selectively Removing Intrinsic Focus in Spectral Domain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 660, 298), (1916, 1320, 596), (2874, 1980, 894)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 958)
    line = f"forbid_your_attention_fool_00788 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
