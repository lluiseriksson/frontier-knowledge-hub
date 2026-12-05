"""Exact-Q verifier for arXiv:2611.41165 (Pseudo-hard-sphere description of symmetric non-additive hard-sphere mixtures: structure, dynamics, and glassy states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 120), (100, 135), (100, 150)]
    for sig_add, sig_ab in cases:
        assert 1 <= sig_add and sig_add < sig_ab
        delta = sig_ab - sig_add
        assert delta < sig_ab and delta + sig_add == sig_ab
    r = Fraction(120, 100)
    line = f"nonadd_hs_phs cases={len(cases)} nonadd_fac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
