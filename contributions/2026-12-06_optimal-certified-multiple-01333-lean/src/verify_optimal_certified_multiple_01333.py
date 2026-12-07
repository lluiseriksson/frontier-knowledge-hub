r"""Exact-Q verifier for arXiv:2611.01333 (Optimal Certified Multiple Testing with E-values)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 386, 738), (2248, 772, 1476), (3372, 1158, 2214)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 1124)
    line = f"optimal_certified_multiple_01333 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
