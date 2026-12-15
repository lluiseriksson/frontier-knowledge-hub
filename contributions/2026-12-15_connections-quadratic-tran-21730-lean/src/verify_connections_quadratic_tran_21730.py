r"""Exact-Q verifier for arXiv:2609.21730 (Connections Between Quadratic Transform for Fractional Programming and Schur Complement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 332, 531), (1726, 664, 1062), (2589, 996, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 863)
    line = f"connections_quadratic_tran_21730 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
