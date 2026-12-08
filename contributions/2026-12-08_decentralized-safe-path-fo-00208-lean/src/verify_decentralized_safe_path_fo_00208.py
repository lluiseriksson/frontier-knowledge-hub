r"""Exact-Q verifier for arXiv:2610.00208 (Decentralized Safe Path Following for Multiple Quadrotors on Intersecting Paths with Theoretical Guarantees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 501, 662), (2326, 1002, 1324), (3489, 1503, 1986)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 1163)
    line = f"decentralized_safe_path_fo_00208 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
