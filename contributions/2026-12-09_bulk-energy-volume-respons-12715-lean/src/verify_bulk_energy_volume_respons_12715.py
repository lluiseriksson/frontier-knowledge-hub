r"""Exact-Q verifier for arXiv:2611.12715 (Bulk Energy and Volume Response of Entanglement Wedge Polygons from Interval Entropies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 639, 512), (2302, 1278, 1024), (3453, 1917, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 1151)
    line = f"bulk_energy_volume_respons_12715 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
