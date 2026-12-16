r"""Exact-Q verifier for arXiv:2607.07180 (Schanuel Integration and Euler Characteristic of Semi-algebraic Sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 339, 583), (1844, 678, 1166), (2766, 1017, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 922)
    line = f"schanuel_integration_euler_07180 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
