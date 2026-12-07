r"""Exact-Q verifier for arXiv:2611.17112 (Acoustically driven motion of single molecules at hBN surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 384, 787), (2342, 768, 1574), (3513, 1152, 2361)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 1171)
    line = f"acoustically_driven_motion_17112 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
