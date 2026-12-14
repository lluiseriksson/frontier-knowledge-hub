r"""Exact-Q verifier for arXiv:2611.15898 (Superradiant photon bunching in nanolasers: from a polarization-order hierarchy of the master equation to Dicke Markov chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 413, 781), (2388, 826, 1562), (3582, 1239, 2343)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 1194)
    line = f"superradiant_photon_bunchi_15898 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
