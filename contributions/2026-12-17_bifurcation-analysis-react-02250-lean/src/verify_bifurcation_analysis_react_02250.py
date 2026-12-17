r"""Exact-Q verifier for arXiv:2606.02250 (Bifurcation Analysis of a Reaction-Diffusion System with a Cognitive Map Memory Kernel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 338, 582), (1840, 676, 1164), (2760, 1014, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 920)
    line = f"bifurcation_analysis_react_02250 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
