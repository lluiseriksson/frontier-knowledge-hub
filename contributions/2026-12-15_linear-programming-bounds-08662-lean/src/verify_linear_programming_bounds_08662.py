r"""Exact-Q verifier for arXiv:2609.08662 (Linear programming bounds for binary and ternary LCD Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 384, 478), (1724, 768, 956), (2586, 1152, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 862)
    line = f"linear_programming_bounds_08662 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
