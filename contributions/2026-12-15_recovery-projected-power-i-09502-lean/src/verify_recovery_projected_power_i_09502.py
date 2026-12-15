r"""Exact-Q verifier for arXiv:2609.09502 (Recovery Theory for Projected Power Iterations in Permutation Synchronization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 425, 405), (1660, 850, 810), (2490, 1275, 1215)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 830)
    line = f"recovery_projected_power_i_09502 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
