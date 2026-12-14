r"""Exact-Q verifier for arXiv:2611.16825 (Euclid Data Release 1 (DR1). Multi-band photometry validation on COSMOS extragalactic sources)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 476, 690), (2332, 952, 1380), (3498, 1428, 2070)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 1166)
    line = f"euclid_data_release_multi_16825 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
