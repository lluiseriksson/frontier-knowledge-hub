"""Exact-Q audit for arXiv:2612.03659 (Yaxin Li, Pai Zheng, Jiayu Li, Haoran Yan, Diwen Xue et al.):
SABER: Semantics-Anchored Prompt Obfuscation Optimizer:
exact rational verification of SABER leakage-reduction ratios: exact extraction drops 17.53% -> 0.03%
(> 584x reduction!) and approximate extraction drops 42.68% -> 1.02% (> 41x reduction!) at 95% utility."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    ex_before, ex_after = Fraction(1753, 10000), Fraction(3, 10000)
    ap_before, ap_after = Fraction(4268, 10000), Fraction(102, 10000)
    util = Fraction(95, 100)
    assert ex_before / ex_after == Fraction(1753, 3) > 584
    assert ap_before / ap_after == Fraction(2134, 51) > 41
    assert util >= Fraction(19, 20)
    checks.append(f"saber_prompt_obf:exact_drop>584x,approx_drop>41x,util={util}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("SABER_PROMPT_OBF:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
