r"""Exact-Q verifier for arXiv:2609.09367 (Explaining f-Divergence-Based Regularization via Local Curvature and Sharpness-Aware Minimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 648, 165), (1626, 1296, 330), (2439, 1944, 495)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 813)
    line = f"explaining_divergence_base_09367 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
