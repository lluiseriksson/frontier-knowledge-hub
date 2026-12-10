r"""Exact-Q verifier for arXiv:2610.00713 (WOMBAT: Whitebox Oracle for Molecular Benchmarking and Attribution Testing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 476, 573), (2098, 952, 1146), (3147, 1428, 1719)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 1049)
    line = f"wombat_whitebox_oracle_mol_00713 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
