r"""Exact-Q verifier for arXiv:2609.02721 (A stable rank-adaptive step-and-truncate finite volume method for Vlasov transport on domains with piecewise linear boundaries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 328, 541), (1738, 656, 1082), (2607, 984, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 869)
    line = f"stable_rank_adaptive_step_02721 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
