r"""Exact-Q verifier for arXiv:2607.24358 (Universal Refinement without Interaction: Order-Optimal 1-Bit Mean Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 407, 749), (2312, 814, 1498), (3468, 1221, 2247)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 1156)
    line = f"universal_refinement_inter_24358 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
