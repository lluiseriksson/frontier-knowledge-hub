"""Exact-Q verifier for arXiv:2612.04268 (HEP conda-forge binary build amortization)."""
import hashlib
from fractions import Fraction

def main():
    u_users, t_build, t_fetch = 500, 600, 5
    src_tot = u_users * t_build
    conda_tot = t_build + u_users * t_fetch
    assert conda_tot < src_tot
    speedup = Fraction(src_tot, conda_tot)
    assert speedup > 96
    line = f"source_s={src_tot} conda_s={conda_tot} speedup={speedup}x"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
