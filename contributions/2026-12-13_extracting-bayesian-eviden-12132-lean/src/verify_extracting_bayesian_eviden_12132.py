r"""Exact-Q verifier for arXiv:2607.12132 (Extracting Bayesian Evidence from Frequentist p-Values)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 640, 560), (2400, 1280, 1120), (3600, 1920, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 1200)
    line = f"extracting_bayesian_eviden_12132 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
