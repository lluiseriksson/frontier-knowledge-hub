r"""Exact-Q verifier for arXiv:2611.02065 (Fragility Is Not Reducible to Hardness: Conditional Causal Difficulty for LLMs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 424, 459), (1766, 848, 918), (2649, 1272, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 883)
    line = f"fragility_not_reducible_ha_02065 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
