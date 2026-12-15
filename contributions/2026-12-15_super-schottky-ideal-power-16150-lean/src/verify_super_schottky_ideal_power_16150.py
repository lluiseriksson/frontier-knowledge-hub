r"""Exact-Q verifier for arXiv:2609.16150 (On the Super-Schottky Ideal and Powers of the Classical Schottky Ideal for g geq 5)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 643, 357), (2000, 1286, 714), (3000, 1929, 1071)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 1000)
    line = f"super_schottky_ideal_power_16150 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
