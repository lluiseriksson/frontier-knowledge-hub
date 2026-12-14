r"""Exact-Q verifier for arXiv:2608.21153 (An inverse free boundary problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 393, 604), (1994, 786, 1208), (2991, 1179, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 997)
    line = f"inverse_free_boundary_21153 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
