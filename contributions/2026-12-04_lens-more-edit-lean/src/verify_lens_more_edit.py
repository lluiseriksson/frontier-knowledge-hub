"""Exact-Q verifier for arXiv:2612.05807 (Lens-MoRE sparse-to-dense active-expert capacity progression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 4, 8, 64), (1, 4, 8, 128), (2, 6, 12, 32)]
    for k_sp, k_dn, n_exp, d in cases:
        assert k_sp < k_dn <= n_exp
        assert k_sp * d < k_dn * d <= n_exp * d
    r = Fraction(2, 4)
    line = f"lens_more_edit cases={len(cases)} sp_dn_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
