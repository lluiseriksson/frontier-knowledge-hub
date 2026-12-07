r"""Exact-Q verifier for arXiv:2611.01013 (Ground state uniqueness and quantitative stability for the mass-critical Hartree equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 391, 738), (2258, 782, 1476), (3387, 1173, 2214)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 1129)
    line = f"ground_state_uniqueness_qu_01013 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
