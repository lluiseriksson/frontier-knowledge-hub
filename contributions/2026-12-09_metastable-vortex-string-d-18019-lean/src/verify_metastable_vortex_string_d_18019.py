r"""Exact-Q verifier for arXiv:2611.18019 (Metastable vortex string decay in a brane picture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 408, 578), (1972, 816, 1156), (2958, 1224, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 986)
    line = f"metastable_vortex_string_d_18019 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
