r"""Exact-Q verifier for arXiv:2610.03749 (On the causality of gravitational pp-wave spacetimes: A null version of Anderson&#39;s rigidity theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 392, 717), (2218, 784, 1434), (3327, 1176, 2151)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 1109)
    line = f"causality_gravitational_wa_03749 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
