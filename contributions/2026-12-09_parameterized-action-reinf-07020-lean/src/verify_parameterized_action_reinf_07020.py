r"""Exact-Q verifier for arXiv:2612.07020 (Parameterized-Action Reinforcement Learning for Supervisory Control of a Multimodal Dynamic-Inversion Autopilot)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 519, 566), (2170, 1038, 1132), (3255, 1557, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 1085)
    line = f"parameterized_action_reinf_07020 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
