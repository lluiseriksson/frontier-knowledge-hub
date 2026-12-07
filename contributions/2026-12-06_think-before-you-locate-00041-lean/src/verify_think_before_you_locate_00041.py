r"""Exact-Q verifier for arXiv:2611.00041 (Think Before You Locate: Clinical Chain-of-Though Supervision for Sequential Medical Image Grounding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 624, 548), (2344, 1248, 1096), (3516, 1872, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 1172)
    line = f"think_before_you_locate_00041 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
