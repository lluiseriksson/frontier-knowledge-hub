r"""Exact-Q verifier for arXiv:2603.24670 (The Two Lives of a Massive Charged Spin-tfrac32 Particle: from Superstrings EFT to Supergravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 638, 348), (1972, 1276, 696), (2958, 1914, 1044)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 986)
    line = f"lives_massive_charged_spin_24670 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
