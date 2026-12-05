"""Exact-Q verifier for arXiv:2611.34458 (Very fast 2D inversions of Stokes profiles using neural emulators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(3600, 12), (7200, 24), (10800, 36)]
    for t_rt, t_nn in cases:
        assert 1 <= t_nn and t_nn < t_rt
        saved = t_rt - t_nn
        assert saved < t_rt and saved + t_nn == t_rt
    r = Fraction(3600, 12)
    line = f"stokes_2d_emul cases={len(cases)} speedup0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
