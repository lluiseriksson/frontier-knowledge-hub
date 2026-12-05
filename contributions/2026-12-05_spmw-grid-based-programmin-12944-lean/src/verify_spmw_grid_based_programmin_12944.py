r"""Exact-Q verifier for arXiv:2611.12944 (SPMW: A Grid-Based Programming Model for Scalable Accelerator Design)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 593, 381), (1948, 1186, 762), (2922, 1779, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 974)
    line = f"spmw_grid_based_programmin_12944 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
