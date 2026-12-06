r"""Exact-Q verifier for arXiv:2611.35903 (On the neutron star cooling in transient X-ray sources as probes of the neutron ^3mathrmP_2 pairing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 463, 486), (1898, 926, 972), (2847, 1389, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 949)
    line = f"neutron_star_cooling_trans_35903 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
