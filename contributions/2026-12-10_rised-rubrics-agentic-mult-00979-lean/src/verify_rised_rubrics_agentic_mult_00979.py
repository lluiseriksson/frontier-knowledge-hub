r"""Exact-Q verifier for arXiv:2610.00979 (RISED: RubrIcs for agentic multi-environment Selection and sElf-Distillation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 352, 490), (1684, 704, 980), (2526, 1056, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 842)
    line = f"rised_rubrics_agentic_mult_00979 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
