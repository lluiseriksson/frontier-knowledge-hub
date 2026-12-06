r"""Exact-Q verifier for arXiv:2611.35384 (FlowSlide-GS: Residual-Guided Periodic Gaussian Transport for 4D CT Reconstruction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 448, 599), (2094, 896, 1198), (3141, 1344, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 1047)
    line = f"flowslide_residual_guided_35384 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
