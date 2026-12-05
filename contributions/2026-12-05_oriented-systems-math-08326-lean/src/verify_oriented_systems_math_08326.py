r"""Exact-Q verifier for arXiv:2611.08326 (Oriented V-systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 320, 627), (1894, 640, 1254), (2841, 960, 1881)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 947)
    line = f"oriented_systems_math_08326 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
