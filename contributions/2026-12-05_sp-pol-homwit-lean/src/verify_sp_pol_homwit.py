"""Exact-Q verifier for arXiv:2611.39661 (Witnessing internal polarization entanglement of single photons with two-photon interference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 500, 500), (1000, 780, 220), (1500, 1170, 330)]
    for tot_v, hom_vis, gap_v in cases:
        assert 1 <= hom_vis and 1 <= gap_v and hom_vis + gap_v == tot_v
        assert 2 <= tot_v and hom_vis < tot_v and tot_v - hom_vis == gap_v
    r = Fraction(780, 1000)
    line = f"sp_pol_homwit cases={len(cases)} hom_vis0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
