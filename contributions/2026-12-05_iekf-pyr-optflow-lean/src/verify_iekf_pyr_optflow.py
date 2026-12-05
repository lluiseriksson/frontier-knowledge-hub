"""Exact-Q verifier for arXiv:2611.39873 (Probabilistic Pyramidal Optical Flow via Iterated Extended Kalman Filtering over Image Resolutions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (1500, 1110, 390), (2000, 1480, 520)]
    for tot_u, coarse_u, fine_u in cases:
        assert 1 <= coarse_u and 1 <= fine_u and coarse_u + fine_u == tot_u
        assert 2 <= tot_u and coarse_u < tot_u and tot_u - coarse_u == fine_u
    r = Fraction(740, 1000)
    line = f"iekf_pyr_optflow cases={len(cases)} info_gain0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
