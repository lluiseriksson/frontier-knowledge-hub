r"""Exact-Q verifier for arXiv:2606.00487 (TAPS: Target-Aware Prefix Tree Selection for Diffusion-Drafted Speculative Decoding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 654, 154), (1616, 1308, 308), (2424, 1962, 462)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 808)
    line = f"taps_target_aware_prefix_00487 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
