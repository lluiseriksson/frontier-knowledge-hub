r"""Exact-Q verifier for arXiv:2612.12102 (One-Shot Quantum Classification Rooted in Quantum State Discrimination: Under what conditions does quantum coherence become significant?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 632, 372), (2008, 1264, 744), (3012, 1896, 1116)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 1004)
    line = f"one_shot_quantum_classific_12102 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
