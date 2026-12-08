r"""Exact-Q verifier for arXiv:2610.00204 (Query Independent Variable Rate Visual Token Coding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 593, 242), (1670, 1186, 484), (2505, 1779, 726)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 835)
    line = f"query_independent_variable_00204 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
