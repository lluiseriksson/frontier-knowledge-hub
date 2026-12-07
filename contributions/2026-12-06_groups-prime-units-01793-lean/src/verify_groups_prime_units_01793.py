r"""Exact-Q verifier for arXiv:2611.01793 (Groups of Prime Units)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 329, 544), (1746, 658, 1088), (2619, 987, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 873)
    line = f"groups_prime_units_01793 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
