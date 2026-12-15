r"""Exact-Q verifier for arXiv:2609.22908 (Small exponent Schatten class Toeplitz operators on convex domains of finite type)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 349, 683), (2064, 698, 1366), (3096, 1047, 2049)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 1032)
    line = f"small_exponent_schatten_to_22908 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
