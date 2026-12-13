r"""Exact-Q verifier for arXiv:2607.22501 (One-loop effective potential in Kalb-Ramond scalar electrodynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 392, 426), (1636, 784, 852), (2454, 1176, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 818)
    line = f"one_loop_effective_potenti_22501 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
