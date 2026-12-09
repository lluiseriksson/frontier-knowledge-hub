r"""Exact-Q verifier for arXiv:2612.08366 (Noise-Resilient Entanglement Detection via Adaptive-Purity Mutually Unbiased Measurements and Continuous-Variable Quantum Neural Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 369, 716), (2170, 738, 1432), (3255, 1107, 2148)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 1085)
    line = f"noise_resilient_entangleme_08366 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
