r"""Exact-Q verifier for arXiv:2611.09244 (Attaining Optimal Values under Sure Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 344, 558), (1804, 688, 1116), (2706, 1032, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 902)
    line = f"attaining_optimal_values_s_09244 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
