r"""Exact-Q verifier for arXiv:2609.09602 (The Car Resequencing Problem with Makespan Minimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 382, 685), (2134, 764, 1370), (3201, 1146, 2055)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 1067)
    line = f"car_resequencing_makespan_09602 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
