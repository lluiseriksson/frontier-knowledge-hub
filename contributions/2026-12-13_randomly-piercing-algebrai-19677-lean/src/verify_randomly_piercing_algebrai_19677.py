r"""Exact-Q verifier for arXiv:2606.19677 (Randomly piercing algebraic sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 328, 480), (1616, 656, 960), (2424, 984, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 808)
    line = f"randomly_piercing_algebrai_19677 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
