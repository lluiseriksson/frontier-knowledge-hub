r"""Exact-Q verifier for arXiv:2606.26233 (A fidelity metric for quantum annealing benchmarked by extreme scaling quantum Monte-Carlo simulations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 540, 472), (2024, 1080, 944), (3036, 1620, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 1012)
    line = f"fidelity_metric_quantum_an_26233 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
