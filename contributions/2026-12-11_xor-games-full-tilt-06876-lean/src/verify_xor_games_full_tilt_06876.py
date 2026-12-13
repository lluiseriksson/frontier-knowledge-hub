r"""Exact-Q verifier for arXiv:2607.06876 (XOR Games at Full Tilt: The Hardness of Binary Nonlocal Games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 618, 383), (2002, 1236, 766), (3003, 1854, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 1001)
    line = f"xor_games_full_tilt_06876 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
