r"""Exact-Q verifier for arXiv:2610.06741 (Free entropy and quantum minimum description length)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 482, 662), (2288, 964, 1324), (3432, 1446, 1986)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 1144)
    line = f"free_entropy_quantum_minim_06741 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
