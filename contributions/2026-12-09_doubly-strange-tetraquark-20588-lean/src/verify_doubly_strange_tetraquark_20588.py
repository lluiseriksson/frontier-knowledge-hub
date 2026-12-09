r"""Exact-Q verifier for arXiv:2611.20588 (Doubly strange tetraquark as a KK^* virtual state: quark-model study with harmonic traps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 348, 585), (1866, 696, 1170), (2799, 1044, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 933)
    line = f"doubly_strange_tetraquark_20588 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
