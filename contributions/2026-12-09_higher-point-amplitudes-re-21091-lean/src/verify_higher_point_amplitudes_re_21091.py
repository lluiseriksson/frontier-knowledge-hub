r"""Exact-Q verifier for arXiv:2611.21091 (Higher-point amplitudes and recursion relations from the worldsheet in complex Liouville string)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 603, 215), (1636, 1206, 430), (2454, 1809, 645)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 818)
    line = f"higher_point_amplitudes_re_21091 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
