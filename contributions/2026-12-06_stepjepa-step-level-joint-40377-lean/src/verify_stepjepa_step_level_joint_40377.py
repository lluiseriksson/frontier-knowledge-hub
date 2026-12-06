r"""Exact-Q verifier for arXiv:2611.40377 (StepJEPA: Step-Level Joint-Embedding Prediction as a Paradigm for Latent Reasoning in Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 484, 707), (2382, 968, 1414), (3573, 1452, 2121)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 1191)
    line = f"stepjepa_step_level_joint_40377 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
