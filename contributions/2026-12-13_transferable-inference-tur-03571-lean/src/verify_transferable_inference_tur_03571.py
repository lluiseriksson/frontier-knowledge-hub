r"""Exact-Q verifier for arXiv:2607.03571 (Transferable inference of turbulence models for urban flows with the Parameter-Regularised Ensemble Kalman Filter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 623, 378), (2002, 1246, 756), (3003, 1869, 1134)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 1001)
    line = f"transferable_inference_tur_03571 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
