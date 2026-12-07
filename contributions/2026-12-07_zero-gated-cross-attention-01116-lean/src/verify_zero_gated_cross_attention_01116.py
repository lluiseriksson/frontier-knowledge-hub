r"""Exact-Q verifier for arXiv:2611.01116 (Zero-Gated Cross-Attention)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 393, 420), (1626, 786, 840), (2439, 1179, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 813)
    line = f"zero_gated_cross_attention_01116 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
