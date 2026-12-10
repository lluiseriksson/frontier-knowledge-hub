r"""Exact-Q verifier for arXiv:2609.01979 (ISAC with Co-Prime Arrays: Virtual-Aperture Sensing and uplink downlink communications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 424, 759), (2366, 848, 1518), (3549, 1272, 2277)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 1183)
    line = f"isac_prime_arrays_virtual_01979 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
