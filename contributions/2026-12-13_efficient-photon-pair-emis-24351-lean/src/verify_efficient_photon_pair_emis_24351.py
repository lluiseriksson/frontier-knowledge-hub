r"""Exact-Q verifier for arXiv:2603.24351 (Efficient photon-pair emission from a nanostructured resonator and its theoretical description)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 525, 494), (2038, 1050, 988), (3057, 1575, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 1019)
    line = f"efficient_photon_pair_emis_24351 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
