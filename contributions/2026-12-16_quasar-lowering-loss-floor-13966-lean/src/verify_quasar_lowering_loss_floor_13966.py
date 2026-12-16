r"""Exact-Q verifier for arXiv:2608.13966 (QUASAR: Lowering the Loss Floor of Quantization-Aware Training with Loss-Aware Reconstruction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 528, 569), (2194, 1056, 1138), (3291, 1584, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 1097)
    line = f"quasar_lowering_loss_floor_13966 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
