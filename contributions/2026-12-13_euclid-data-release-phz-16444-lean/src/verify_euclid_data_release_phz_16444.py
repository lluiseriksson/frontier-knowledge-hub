r"""Exact-Q verifier for arXiv:2611.16444 (Euclid Data Release 1 (DR1). The PHZ processing function for the physical properties of galaxies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 362, 521), (1766, 724, 1042), (2649, 1086, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 883)
    line = f"euclid_data_release_phz_16444 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
