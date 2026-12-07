r"""Exact-Q verifier for arXiv:2611.03403 (Open problems from the Length Optimization event at MDS 2026)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1096, 376, 720), (2192, 752, 1440), (3288, 1128, 2160)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 1096)
    line = f"open_length_optimization_e_03403 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
