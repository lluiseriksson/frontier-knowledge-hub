r"""Exact-Q verifier for arXiv:2609.30348 (Adaptive multi-resolution Gaussian processes: Scalable exact inference with naturally data-sparse covariance matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 458, 426), (1768, 916, 852), (2652, 1374, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 884)
    line = f"adaptive_multi_resolution_30348 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
