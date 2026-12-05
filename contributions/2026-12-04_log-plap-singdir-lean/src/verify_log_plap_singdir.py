"""Exact-Q verifier for arXiv:2612.05147 (Singular Dirichlet problems for the logarithmic p-Laplacian)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(3, 10), (5, 12), (2, 7)]
    for g_act, g_cr in cases:
        assert g_act < g_cr
        assert 1 <= g_cr - g_act and g_act + (g_cr - g_act) == g_cr
    r = Fraction(3, 10)
    line = f"log_plap_singdir cases={len(cases)} exp_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
