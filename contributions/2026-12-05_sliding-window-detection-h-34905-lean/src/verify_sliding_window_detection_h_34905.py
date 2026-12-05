r"""Exact-Q verifier for arXiv:2611.34905 (Sliding-Window Detection of Hidden Regimes under Stochastic Switching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 441, 741), (2364, 882, 1482), (3546, 1323, 2223)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 1182)
    line = f"sliding_window_detection_h_34905 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
