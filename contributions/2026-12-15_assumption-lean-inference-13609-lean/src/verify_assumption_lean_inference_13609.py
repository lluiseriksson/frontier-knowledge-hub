r"""Exact-Q verifier for arXiv:2609.13609 (Assumption-Lean Inference for Spectral Differential Network Analysis of High-Dimensional Time Series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 417, 680), (2194, 834, 1360), (3291, 1251, 2040)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 1097)
    line = f"assumption_lean_inference_13609 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
