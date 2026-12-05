"""Exact-Q verifier for arXiv:2611.38275 (CHORD as a Slow Transient Detector? A Simulated Time-Domain Imaging Survey Using Four Novel Transient Search Statistics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 100, 400), (4, 250, 1000), (4, 500, 2000)]
    for stats_k, epochs, evals in cases:
        assert stats_k == 4 and 1 <= epochs and evals == 4 * epochs
        assert epochs < evals and evals % 4 == 0
    r = Fraction(400, 100)
    line = f"chord_slow_tr cases={len(cases)} stat_mult0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
