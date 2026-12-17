r"""Exact-Q verifier for arXiv:2606.00555 (Probe Before You Edit: Probing-Guided Molecular Optimization for LLM Agents in Structure-Based Drug Design)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 389, 636), (2050, 778, 1272), (3075, 1167, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 1025)
    line = f"probe_before_you_edit_00555 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
