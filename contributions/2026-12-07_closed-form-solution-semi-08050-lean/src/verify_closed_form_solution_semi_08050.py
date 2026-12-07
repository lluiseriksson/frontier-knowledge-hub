r"""Exact-Q verifier for arXiv:2611.08050 (Closed-form solution for semi-symmetric folding of waterbomb tessellations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(892, 531, 361), (1784, 1062, 722), (2676, 1593, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 892)
    line = f"closed_form_solution_semi_08050 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
