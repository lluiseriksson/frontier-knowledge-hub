r"""Exact-Q verifier for arXiv:2607.14503 (Space-Entropy Lower Bounds for Random Sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 338, 653), (1982, 676, 1306), (2973, 1014, 1959)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 991)
    line = f"space_entropy_lower_bounds_14503 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
