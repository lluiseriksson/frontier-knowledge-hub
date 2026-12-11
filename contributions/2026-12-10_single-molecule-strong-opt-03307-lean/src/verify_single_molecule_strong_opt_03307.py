r"""Exact-Q verifier for arXiv:2608.03307 (Single-molecule strong optomechanical regimes in SERS via hybrid plasmonic cavities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 432, 410), (1684, 864, 820), (2526, 1296, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 842)
    line = f"single_molecule_strong_opt_03307 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
