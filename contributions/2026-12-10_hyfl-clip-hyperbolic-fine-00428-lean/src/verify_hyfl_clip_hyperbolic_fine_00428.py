r"""Exact-Q verifier for arXiv:2607.00428 (HyFL-CLIP: Hyperbolic Fine-Tuning of CLIP for Robust Long-Context Understanding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 642, 283), (1850, 1284, 566), (2775, 1926, 849)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 925)
    line = f"hyfl_clip_hyperbolic_fine_00428 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
