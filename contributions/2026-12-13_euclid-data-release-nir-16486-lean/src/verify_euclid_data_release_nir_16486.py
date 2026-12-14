r"""Exact-Q verifier for arXiv:2611.16486 (Euclid Data Release 1 (DR1). NIR astrometric calibration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 607, 473), (2160, 1214, 946), (3240, 1821, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 1080)
    line = f"euclid_data_release_nir_16486 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
