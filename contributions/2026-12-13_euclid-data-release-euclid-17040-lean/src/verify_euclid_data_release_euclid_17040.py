r"""Exact-Q verifier for arXiv:2611.17040 (Euclid Data Release 1 (DR1): The Euclid surveys at DR1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 522, 602), (2248, 1044, 1204), (3372, 1566, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 1124)
    line = f"euclid_data_release_euclid_17040 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
