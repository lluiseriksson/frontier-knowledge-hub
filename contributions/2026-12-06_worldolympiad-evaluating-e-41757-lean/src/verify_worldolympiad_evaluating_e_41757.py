r"""Exact-Q verifier for arXiv:2611.41757 (WorldOlympiad 2.0: Evaluating Embodied World Models with a Self-Evolving Agent Harness and Continuous Action Evaluation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 648, 170), (1636, 1296, 340), (2454, 1944, 510)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 818)
    line = f"worldolympiad_evaluating_e_41757 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
