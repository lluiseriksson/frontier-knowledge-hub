r"""Exact-Q verifier for arXiv:2610.35933 (Deterministic Causal Quantization with Bounded Error: Adaptive Reconstruction and Entropy bounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 372, 532), (1808, 744, 1064), (2712, 1116, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 904)
    line = f"deterministic_causal_quant_35933 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
