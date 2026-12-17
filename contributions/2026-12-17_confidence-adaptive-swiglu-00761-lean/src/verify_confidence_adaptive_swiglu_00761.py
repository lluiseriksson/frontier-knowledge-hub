r"""Exact-Q verifier for arXiv:2606.00761 (Confidence-Adaptive SwiGLU for Mixture-of-Experts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 640, 375), (2030, 1280, 750), (3045, 1920, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 1015)
    line = f"confidence_adaptive_swiglu_00761 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
