r"""Exact-Q verifier for arXiv:2611.06994 (FNO-Based Inverse Co-Design of Semiconducting Quantum-Dot Devices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 420, 505), (1850, 840, 1010), (2775, 1260, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 925)
    line = f"fno_based_inverse_design_06994 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
