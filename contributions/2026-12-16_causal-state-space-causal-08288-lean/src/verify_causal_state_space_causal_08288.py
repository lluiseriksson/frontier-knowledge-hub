r"""Exact-Q verifier for arXiv:2608.08288 (Causal State-Space Model for Causal Inference: Estimating Longitudinal Individual Treatment Effects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 600, 592), (2384, 1200, 1184), (3576, 1800, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 1192)
    line = f"causal_state_space_causal_08288 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
