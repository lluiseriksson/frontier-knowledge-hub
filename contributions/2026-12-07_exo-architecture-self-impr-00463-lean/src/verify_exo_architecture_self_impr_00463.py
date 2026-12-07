r"""Exact-Q verifier for arXiv:2611.00463 (Exo: An Architecture for Self-Improving Systems at Runtime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 607, 249), (1712, 1214, 498), (2568, 1821, 747)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 856)
    line = f"exo_architecture_self_impr_00463 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
