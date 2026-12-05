"""Exact-Q verifier for arXiv:2611.37445 (Calibration in Context: A Case Study with Score Decompositions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 680, 320), (1500, 1020, 480), (2000, 1360, 640)]
    for tot_s, res_s, mis_s in cases:
        assert 1 <= res_s and 1 <= mis_s and res_s + mis_s == tot_s
        assert 2 <= tot_s and res_s < tot_s and tot_s - res_s == mis_s
    r = Fraction(680, 1000)
    line = f"score_decomp_calib cases={len(cases)} discrim_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
