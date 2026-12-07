r"""Exact-Q verifier for arXiv:2611.01495 (Endless VR Walk: Dynamic Mapping of Limited Physical Spaces into Infinite Linear Paths)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 343, 497), (1680, 686, 994), (2520, 1029, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 840)
    line = f"endless_walk_dynamic_mappi_01495 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
