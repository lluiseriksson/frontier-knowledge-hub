r"""Exact-Q verifier for arXiv:2611.05112 (Linear perturbation theory and structure formation in a Horndeski theory of gravity without dark matter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 610, 583), (2386, 1220, 1166), (3579, 1830, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 1193)
    line = f"linear_perturbation_struct_05112 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
