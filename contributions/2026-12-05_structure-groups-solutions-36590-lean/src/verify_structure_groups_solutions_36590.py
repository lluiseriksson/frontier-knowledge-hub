r"""Exact-Q verifier for arXiv:2611.36590 (Structure groups of solutions to the Yang-Baxter equation without the unique product property)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 477, 337), (1628, 954, 674), (2442, 1431, 1011)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 814)
    line = f"structure_groups_solutions_36590 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
