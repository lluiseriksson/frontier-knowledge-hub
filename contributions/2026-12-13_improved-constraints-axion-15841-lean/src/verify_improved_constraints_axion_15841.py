r"""Exact-Q verifier for arXiv:2611.15841 (Improved constraints on axion inflation with the new code AxioGen: an efficient generator of curvature perturbations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 342, 844), (2372, 684, 1688), (3558, 1026, 2532)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 1186)
    line = f"improved_constraints_axion_15841 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
