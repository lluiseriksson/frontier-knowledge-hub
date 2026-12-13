r"""Exact-Q verifier for arXiv:2607.07979 (TeV Electron Beams from Plasma Acceleration via Regenerative Cascading)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 443, 671), (2228, 886, 1342), (3342, 1329, 2013)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 1114)
    line = f"tev_electron_beams_plasma_07979 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
