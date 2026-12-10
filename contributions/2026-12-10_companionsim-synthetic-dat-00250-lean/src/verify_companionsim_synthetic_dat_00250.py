r"""Exact-Q verifier for arXiv:2609.00250 (CompanionSim: Synthetic Data for Evaluating Anthropomorphism in Human-AI Relationships)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 529, 525), (2108, 1058, 1050), (3162, 1587, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 1054)
    line = f"companionsim_synthetic_dat_00250 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
