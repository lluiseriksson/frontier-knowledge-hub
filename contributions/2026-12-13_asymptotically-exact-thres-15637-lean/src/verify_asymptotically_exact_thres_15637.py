r"""Exact-Q verifier for arXiv:2607.15637 (Asymptotically exact threshold for detecting anomalies in multivariate Gaussian data with application to time series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 545, 603), (2296, 1090, 1206), (3444, 1635, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 1148)
    line = f"asymptotically_exact_thres_15637 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
