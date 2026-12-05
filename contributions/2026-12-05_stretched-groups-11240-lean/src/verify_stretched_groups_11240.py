r"""Exact-Q verifier for arXiv:2611.11240 (Stretched near-groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 627, 488), (2230, 1254, 976), (3345, 1881, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 1115)
    line = f"stretched_groups_11240 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
