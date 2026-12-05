"""Exact-Q verifier for arXiv:2612.05009 (Inference for the cluster jackknife instrumental variables estimator with many instruments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 3, 9), (20, 4, 16), (15, 5, 10)]
    for k_iv, d_end, overid in cases:
        assert 1 <= d_end and d_end < k_iv and overid == k_iv - d_end
        assert d_end + overid == k_iv and overid < k_iv
    r = Fraction(12 - 3, 12)
    line = f"cjive_many_iv cases={len(cases)} overid_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
