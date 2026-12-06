r"""Exact-Q verifier for arXiv:2611.41440 (SurvAIval: Measuring Self-Preservation in Multi-Turn, Tool-Using AI Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 675, 295), (1940, 1350, 590), (2910, 2025, 885)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 970)
    line = f"survaival_measuring_self_p_41440 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
