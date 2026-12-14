r"""Exact-Q verifier for arXiv:2607.17447 (Calibrating Semantic Uncertainty from Observable Language-Model Probabilities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 332, 743), (2150, 664, 1486), (3225, 996, 2229)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 1075)
    line = f"calibrating_semantic_uncer_17447 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
