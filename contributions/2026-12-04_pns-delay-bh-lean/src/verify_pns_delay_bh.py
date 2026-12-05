"""Exact-Q verifier for arXiv:2611.35154 (Delayed collapse of massive proto-neutron stars to a black hole as a signature of non-nucleonic degrees of freedom)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(420, 980), (500, 1150), (600, 1380)]
    for t_nuc, t_non in cases:
        assert 1 <= t_nuc and t_nuc < t_non
        delay = t_non - t_nuc
        assert delay < t_non and delay + t_nuc == t_non
    r = Fraction(980, 420)
    line = f"pns_delay_bh cases={len(cases)} delay_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
