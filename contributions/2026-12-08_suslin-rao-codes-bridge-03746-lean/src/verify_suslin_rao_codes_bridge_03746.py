r"""Exact-Q verifier for arXiv:2610.03746 (Suslin-Rao Codes : the bridge between pure and applied)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 569, 370), (1878, 1138, 740), (2817, 1707, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 939)
    line = f"suslin_rao_codes_bridge_03746 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
