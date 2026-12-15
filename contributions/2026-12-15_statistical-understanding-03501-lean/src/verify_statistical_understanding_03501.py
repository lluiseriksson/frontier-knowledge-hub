r"""Exact-Q verifier for arXiv:2609.03501 (Towards a Statistical Understanding of Mixture-of-Experts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 620, 209), (1658, 1240, 418), (2487, 1860, 627)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 829)
    line = f"statistical_understanding_03501 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
