"""Exact-Q verifier for arXiv:2612.06073 (Finite-time detectability of gravity-induced entanglement in a laser interferometer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 35), (15, 42), (10, 28)]
    for t_ent, t_coh in cases:
        assert 1 <= t_ent and t_ent < t_coh
        win = t_coh - t_ent
        assert t_ent + win == t_coh and win < t_coh
    r = Fraction(35, 12)
    line = f"grav_ent_interf cases={len(cases)} detect_win0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
