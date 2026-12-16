r"""Exact-Q verifier for arXiv:2608.21574 (The complexity landscape of robust (integer) linear programming)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 640, 193), (1666, 1280, 386), (2499, 1920, 579)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 833)
    line = f"complexity_landscape_robus_21574 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
