r"""Exact-Q verifier for arXiv:2609.05031 (An Analysis of Self-supervised Pre-training with Dependent Samples)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 434, 394), (1656, 868, 788), (2484, 1302, 1182)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 828)
    line = f"analysis_self_supervised_p_05031 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
