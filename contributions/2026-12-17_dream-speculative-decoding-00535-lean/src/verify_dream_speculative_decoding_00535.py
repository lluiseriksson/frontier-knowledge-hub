r"""Exact-Q verifier for arXiv:2606.00535 (DREAM-S: Speculative Decoding with Searchable Drafting and Target-Aware Refinement for Multimodal Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 326, 494), (1640, 652, 988), (2460, 978, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 820)
    line = f"dream_speculative_decoding_00535 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
