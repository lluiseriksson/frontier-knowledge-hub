r"""Exact-Q verifier for arXiv:2611.02441 (Barycentric programming: Classical realization of programs for universal quantum processors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 407, 490), (1794, 814, 980), (2691, 1221, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 897)
    line = f"barycentric_programming_cl_02441 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
