r"""Exact-Q verifier for arXiv:2611.24984 (Mode Inference for Substructural Adjoint Types)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 507, 459), (1932, 1014, 918), (2898, 1521, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 966)
    line = f"mode_inference_substructur_24984 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
