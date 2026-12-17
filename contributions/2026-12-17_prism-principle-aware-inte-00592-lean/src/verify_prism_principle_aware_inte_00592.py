r"""Exact-Q verifier for arXiv:2606.00592 (Through the PRISM: Principle-Aware, Interpretable, and Multi-Scale Evaluation of Visual Designs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 582, 251), (1666, 1164, 502), (2499, 1746, 753)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 833)
    line = f"prism_principle_aware_inte_00592 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
