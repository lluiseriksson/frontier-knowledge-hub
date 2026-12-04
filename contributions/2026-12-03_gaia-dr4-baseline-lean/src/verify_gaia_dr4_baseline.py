"""Exact-Q verifier for arXiv:2612.02808 (Gaia DR4 astrometric baseline scaling)."""
import hashlib
from fractions import Fraction

def main():
    t_dr3, t_dr4 = 34, 66  # months of mission data
    pm_var_gain = Fraction(t_dr4 ** 3, t_dr3 ** 3)
    assert pm_var_gain > 7
    assert t_dr4 ** 3 == 287496 and t_dr3 ** 3 == 39304
    line = f"DR3={t_dr3}mo DR4={t_dr4}mo pm_var_gain={pm_var_gain}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
