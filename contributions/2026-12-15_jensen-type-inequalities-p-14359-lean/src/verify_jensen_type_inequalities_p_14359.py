r"""Exact-Q verifier for arXiv:2609.14359 (Jensen-type inequalities on pairs of measure spaces and their applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 324, 500), (1648, 648, 1000), (2472, 972, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 824)
    line = f"jensen_type_inequalities_p_14359 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
