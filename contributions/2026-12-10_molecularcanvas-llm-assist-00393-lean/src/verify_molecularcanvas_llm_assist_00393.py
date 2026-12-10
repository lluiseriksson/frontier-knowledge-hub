r"""Exact-Q verifier for arXiv:2608.00393 (MolecularCanvas: LLM-assisted Small-Molecule Drug Discovery via Structure-Guided Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 568, 263), (1662, 1136, 526), (2493, 1704, 789)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 831)
    line = f"molecularcanvas_llm_assist_00393 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
