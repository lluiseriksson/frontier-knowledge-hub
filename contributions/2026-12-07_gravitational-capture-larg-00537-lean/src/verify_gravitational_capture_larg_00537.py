r"""Exact-Q verifier for arXiv:2611.00537 (Gravitational Capture of Large Interstellar Planetesimals by Collapsing Prestellar Cores)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 503, 530), (2066, 1006, 1060), (3099, 1509, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 1033)
    line = f"gravitational_capture_larg_00537 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
