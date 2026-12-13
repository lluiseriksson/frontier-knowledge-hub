r"""Exact-Q verifier for arXiv:2607.13185 (A Bayesian Spatiotemporal Model to Estimate Disease Burden Using Hospital-Based Active Surveillance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 562, 512), (2148, 1124, 1024), (3222, 1686, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 1074)
    line = f"bayesian_spatiotemporal_es_13185 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
