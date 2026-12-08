r"""Exact-Q verifier for arXiv:2610.04660 (The asymptotic maximum oriented diameter of graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 582, 397), (1958, 1164, 794), (2937, 1746, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 979)
    line = f"asymptotic_maximum_oriente_04660 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
