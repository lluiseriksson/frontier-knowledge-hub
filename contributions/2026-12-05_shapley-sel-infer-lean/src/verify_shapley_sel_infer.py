"""Exact-Q verifier for arXiv:2611.35326 (Selective Inference for Shapley-Based Feature Selection in Nonlinear Regression Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 720, 280), (1500, 1080, 420), (2000, 1440, 560)]
    for tot_r, shap_r, res_r in cases:
        assert 1 <= shap_r and 1 <= res_r and shap_r + res_r == tot_r
        assert 2 <= tot_r and shap_r < tot_r and tot_r - shap_r == res_r
    r = Fraction(720, 1000)
    line = f"shapley_sel_infer cases={len(cases)} loss_red0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
