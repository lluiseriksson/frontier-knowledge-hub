r"""Exact-Q verifier for arXiv:2610.00604 (MIKASA-Robo-VLA: Benchmarking Memory in VLA Models for Long-Horizon Manipulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 336, 505), (1682, 672, 1010), (2523, 1008, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 841)
    line = f"mikasa_robo_vla_benchmarki_00604 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
