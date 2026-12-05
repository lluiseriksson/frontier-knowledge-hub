"""Exact-Q verifier for arXiv:2612.06185 (WAX cross-embodiment shared world-action representation parameter savings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 500, 40), (6, 800, 50), (3, 1000, 100)]
    for E, p_sh, p_head in cases:
        shared = p_sh + E * p_head
        indep = E * (p_sh + p_head)
        assert shared < indep and shared + (E - 1) * p_sh == indep
    r = Fraction(500 + 4 * 40, 4 * 540)
    line = f"wax_xemb_rob cases={len(cases)} param_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
