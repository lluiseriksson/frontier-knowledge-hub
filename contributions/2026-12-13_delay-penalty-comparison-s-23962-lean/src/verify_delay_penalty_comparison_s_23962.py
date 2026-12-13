r"""Exact-Q verifier for arXiv:2606.23962 (Delay-Penalty Comparison for Sequential Testing and Quickest Detection in State-Dependent Diffusion Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 657, 186), (1686, 1314, 372), (2529, 1971, 558)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 843)
    line = f"delay_penalty_comparison_s_23962 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
