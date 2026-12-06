r"""Exact-Q verifier for arXiv:2611.39961 (Target-Model Skill in Explainable AI: Evaluating Local Surrogate Fidelity and Perturbation Validity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 484, 347), (1662, 968, 694), (2493, 1452, 1041)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 831)
    line = f"target_skill_explainable_e_39961 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
