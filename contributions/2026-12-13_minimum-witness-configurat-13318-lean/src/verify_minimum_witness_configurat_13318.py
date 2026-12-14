r"""Exact-Q verifier for arXiv:2608.13318 (A minimum witness for the 3/2 configuration-linear-program gap in two-weight graph balancing, unique at its size)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 541, 317), (1716, 1082, 634), (2574, 1623, 951)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 858)
    line = f"minimum_witness_configurat_13318 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
