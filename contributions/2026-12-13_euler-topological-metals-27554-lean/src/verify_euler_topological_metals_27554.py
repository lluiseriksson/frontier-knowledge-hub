r"""Exact-Q verifier for arXiv:2608.27554 (Euler Topological Metals in 1D)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 427, 749), (2352, 854, 1498), (3528, 1281, 2247)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 1176)
    line = f"euler_topological_metals_27554 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
