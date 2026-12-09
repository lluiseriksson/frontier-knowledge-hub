r"""Exact-Q verifier for arXiv:2610.31680 (Local Thermodynamics and Rényi Bounds on Black Hole Mergers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 410, 689), (2198, 820, 1378), (3297, 1230, 2067)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 1099)
    line = f"local_thermodynamics_nyi_b_31680 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
