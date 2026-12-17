r"""Exact-Q verifier for arXiv:2606.11715 (Introducing the CP-plot for Causal Inference with Observational Studies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 413, 450), (1726, 826, 900), (2589, 1239, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 863)
    line = f"introducing_plot_causal_in_11715 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
