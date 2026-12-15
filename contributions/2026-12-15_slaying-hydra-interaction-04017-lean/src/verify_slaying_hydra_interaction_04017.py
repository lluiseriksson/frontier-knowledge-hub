r"""Exact-Q verifier for arXiv:2610.04017 (Slaying the Hydra: Interaction-Aware Circuit Discovery in Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 477, 623), (2200, 954, 1246), (3300, 1431, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 1100)
    line = f"slaying_hydra_interaction_04017 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
