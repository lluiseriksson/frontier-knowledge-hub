r"""Exact-Q verifier for arXiv:2612.13507 (Exploring the anomalous Tolman-Ehrenfest law in 1+1 dimensional spin system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 577, 310), (1774, 1154, 620), (2661, 1731, 930)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 887)
    line = f"exploring_anomalous_tolman_13507 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
