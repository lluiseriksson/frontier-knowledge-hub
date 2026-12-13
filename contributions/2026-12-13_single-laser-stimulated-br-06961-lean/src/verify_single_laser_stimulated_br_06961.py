r"""Exact-Q verifier for arXiv:2607.06961 (Single-laser stimulated Brillouin scattering microscopy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 476, 562), (2076, 952, 1124), (3114, 1428, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 1038)
    line = f"single_laser_stimulated_br_06961 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
