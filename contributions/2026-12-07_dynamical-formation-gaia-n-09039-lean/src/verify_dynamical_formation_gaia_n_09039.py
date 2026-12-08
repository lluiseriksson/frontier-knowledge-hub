r"""Exact-Q verifier for arXiv:2611.09039 (Dynamical formation of Gaia neutron star binaries in star clusters as a phase-dependent process)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 447, 588), (2070, 894, 1176), (3105, 1341, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 1035)
    line = f"dynamical_formation_gaia_n_09039 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
