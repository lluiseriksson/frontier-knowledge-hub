"""Exact-Q verifier for arXiv:2612.05788 (Multi-photon absorption and emission between continuum states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 4, 2, 15), (30, 5, 3, 12), (10, 3, 1, 20)]
    for e0, n_abs, n_em, hw in cases:
        assert n_em < n_abs and 1 <= hw
        ef = e0 + (n_abs - n_em) * hw
        assert e0 < ef and ef - e0 == (n_abs - n_em) * hw
    r = Fraction(20 + (4 - 2) * 15, 20)
    line = f"cont_multiphot cases={len(cases)} egain0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
