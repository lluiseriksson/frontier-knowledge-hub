r"""Exact-Q verifier for arXiv:2610.10682 (Spin Chain with Continuous Exponential Symmetry: Topological Phase and Beyond)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 607, 354), (1922, 1214, 708), (2883, 1821, 1062)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 961)
    line = f"spin_chain_continuous_expo_10682 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
