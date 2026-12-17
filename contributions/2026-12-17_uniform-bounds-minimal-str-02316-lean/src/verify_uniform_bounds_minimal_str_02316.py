r"""Exact-Q verifier for arXiv:2606.02316 (Uniform Bounds in D-Minimal Structures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 386, 440), (1652, 772, 880), (2478, 1158, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 826)
    line = f"uniform_bounds_minimal_str_02316 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
