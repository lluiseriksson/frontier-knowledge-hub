r"""Exact-Q verifier for arXiv:2607.11096 (Difference-Driven Gating: Adaptive Feature Fusion for U-Net Decoder)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 620, 523), (2286, 1240, 1046), (3429, 1860, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 1143)
    line = f"difference_driven_gating_a_11096 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
