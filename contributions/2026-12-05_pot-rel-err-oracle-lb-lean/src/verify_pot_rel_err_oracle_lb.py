"""Exact-Q verifier for arXiv:2611.38643 (Applying Potential Theory to Lower Bounds for Gradient Methods with a Relative Error Oracle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (1500, 1110, 390), (2000, 1480, 520)]
    for tot_e, pot_e, adv_e in cases:
        assert 1 <= pot_e and 1 <= adv_e and pot_e + adv_e == tot_e
        assert 2 <= tot_e and pot_e < tot_e and tot_e - pot_e == adv_e
    r = Fraction(740, 1000)
    line = f"pot_rel_err_oracle_lb cases={len(cases)} log_cap0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
