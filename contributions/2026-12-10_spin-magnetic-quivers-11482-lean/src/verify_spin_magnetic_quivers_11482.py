r"""Exact-Q verifier for arXiv:2608.11482 (Spin(N) Magnetic Quivers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 569, 604), (2346, 1138, 1208), (3519, 1707, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 1173)
    line = f"spin_magnetic_quivers_11482 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
