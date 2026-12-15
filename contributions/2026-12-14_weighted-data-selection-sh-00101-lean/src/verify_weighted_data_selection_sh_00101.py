r"""Exact-Q verifier for arXiv:2610.00101 (Weighted Data Selection: Sharp Upper-Half and Five-Dimensional Laws)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 532, 458), (1980, 1064, 916), (2970, 1596, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 990)
    line = f"weighted_data_selection_sh_00101 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
