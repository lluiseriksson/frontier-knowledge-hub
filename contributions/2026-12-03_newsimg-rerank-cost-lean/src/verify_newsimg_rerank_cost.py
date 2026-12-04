"""Exact-Q verifier for arXiv:2612.03476 (Cross-modal news image retrieve-then-rerank speedup)."""
import hashlib
from fractions import Fraction

def main():
    n_corp, k_top, c_bi, c_vlm = 50000, 50, 1, 100
    two_stage = n_corp * c_bi + k_top * c_vlm
    full_vlm = n_corp * c_vlm
    assert two_stage < full_vlm
    assert Fraction(full_vlm, two_stage) > 90
    line = f"two_stage={two_stage} full_vlm={full_vlm} speedup={Fraction(full_vlm, two_stage)}x"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
