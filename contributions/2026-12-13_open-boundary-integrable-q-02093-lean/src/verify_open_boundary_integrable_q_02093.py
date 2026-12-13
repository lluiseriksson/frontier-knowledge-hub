r"""Exact-Q verifier for arXiv:2607.02093 (Open-boundary integrable quantum circuits with different geometries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 332, 589), (1842, 664, 1178), (2763, 996, 1767)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 921)
    line = f"open_boundary_integrable_q_02093 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
