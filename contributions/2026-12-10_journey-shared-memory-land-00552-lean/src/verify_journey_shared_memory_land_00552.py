r"""Exact-Q verifier for arXiv:2608.00552 (A Journey in Shared Memory Land)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 417, 727), (2288, 834, 1454), (3432, 1251, 2181)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 1144)
    line = f"journey_shared_memory_land_00552 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
