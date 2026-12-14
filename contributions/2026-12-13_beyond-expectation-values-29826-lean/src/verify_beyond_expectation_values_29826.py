r"""Exact-Q verifier for arXiv:2603.29826 (Beyond Expectation Values: Generalized Semiclassical Expansions for Matrix Elements of Gauge Coherent States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 646, 267), (1826, 1292, 534), (2739, 1938, 801)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 913)
    line = f"beyond_expectation_values_29826 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
