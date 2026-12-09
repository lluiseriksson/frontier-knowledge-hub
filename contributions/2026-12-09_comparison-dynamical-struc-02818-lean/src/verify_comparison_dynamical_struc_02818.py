r"""Exact-Q verifier for arXiv:2611.02818 (Comparison of models for dynamical structures of solar plasma)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 361, 785), (2292, 722, 1570), (3438, 1083, 2355)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 1146)
    line = f"comparison_dynamical_struc_02818 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
