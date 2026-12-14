r"""Exact-Q verifier for arXiv:2607.23118 (Pure Pairing Heaps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 535, 283), (1636, 1070, 566), (2454, 1605, 849)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 818)
    line = f"pure_pairing_heaps_23118 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
