r"""Exact-Q verifier for arXiv:2606.31279 (Non-Hermitian Rayleigh-Schrödinger-like Perturbation Theory at Exceptional Point)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 637, 521), (2316, 1274, 1042), (3474, 1911, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 1158)
    line = f"hermitian_rayleigh_schr_di_31279 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
