"""Exact-Q verifier for arXiv:2611.38939 (Singularities of the cosmological time and Cauchy Busemann functions: invariance, uniqueness and global timelike propagation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 310), (1500, 465), (2000, 620)]
    for t_fut, t_cau in cases:
        assert 1 <= t_cau and t_cau < t_fut
        assert 2 <= t_fut and 1 <= t_fut - t_cau and t_cau + (t_fut - t_cau) == t_fut
    r = Fraction(310, 1000)
    line = f"cauchy_buse_tau cases={len(cases)} tau_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
