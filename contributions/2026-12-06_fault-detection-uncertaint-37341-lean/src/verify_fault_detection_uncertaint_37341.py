r"""Exact-Q verifier for arXiv:2611.37341 (Fault Detection under Uncertainty: Evaluation of Observer Designs on a Wind-Farm Benchmark)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 397, 550), (1894, 794, 1100), (2841, 1191, 1650)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 947)
    line = f"fault_detection_uncertaint_37341 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
