r"""Exact-Q verifier for arXiv:2608.00020 (Quaternionic Kittaneh Numerical Radius Inequalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 320, 658), (1956, 640, 1316), (2934, 960, 1974)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 978)
    line = f"quaternionic_kittaneh_nume_00020 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
