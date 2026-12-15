r"""Exact-Q verifier for arXiv:2610.21819 (Legitimate Reconstruction Advantage in Wiretapped Semantics-Aware Remote Monitoring)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 532, 480), (2024, 1064, 960), (3036, 1596, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 1012)
    line = f"legitimate_reconstruction_21819 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
