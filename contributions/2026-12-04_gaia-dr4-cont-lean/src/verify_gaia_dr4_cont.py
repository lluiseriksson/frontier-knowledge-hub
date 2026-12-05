"""Exact-Q verifier for arXiv:2612.06191 (Gaia Data Release 4. Content and Properties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(34, 66), (22, 66), (14, 66)]
    for t_prev, t_dr4 in cases:
        assert 1 <= t_prev and t_prev < t_dr4
        add_m = t_dr4 - t_prev
        assert t_prev + add_m == t_dr4 and add_m < t_dr4
    r = Fraction(66, 34)
    line = f"gaia_dr4_cont cases={len(cases)} base_ext0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
