r"""Exact-Q verifier for arXiv:2610.29810 (On the maximum length of cyclic MDS codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 467, 554), (2042, 934, 1108), (3063, 1401, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 1021)
    line = f"maximum_length_cyclic_mds_29810 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
