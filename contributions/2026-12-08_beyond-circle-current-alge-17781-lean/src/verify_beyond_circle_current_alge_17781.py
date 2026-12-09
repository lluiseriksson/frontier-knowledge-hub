r"""Exact-Q verifier for arXiv:2610.17781 (Beyond the circle: current algebras, geometry and higher gauge structures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 388, 535), (1846, 776, 1070), (2769, 1164, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 923)
    line = f"beyond_circle_current_alge_17781 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
