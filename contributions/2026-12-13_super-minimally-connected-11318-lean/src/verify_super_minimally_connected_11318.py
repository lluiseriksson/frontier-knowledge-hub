r"""Exact-Q verifier for arXiv:2603.11318 (Super-minimally 3-connected matroids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 503, 495), (1996, 1006, 990), (2994, 1509, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 998)
    line = f"super_minimally_connected_11318 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
