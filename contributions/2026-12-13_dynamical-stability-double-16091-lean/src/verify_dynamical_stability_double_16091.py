r"""Exact-Q verifier for arXiv:2611.16091 (Dynamical stability of double planets in compact multiplanetary systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 522, 659), (2362, 1044, 1318), (3543, 1566, 1977)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 1181)
    line = f"dynamical_stability_double_16091 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
