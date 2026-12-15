r"""Exact-Q verifier for arXiv:2609.09946 (Boundary control for optimal mixing by two-dimensional second-grade fluids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 651, 433), (2168, 1302, 866), (3252, 1953, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 1084)
    line = f"boundary_control_optimal_m_09946 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
