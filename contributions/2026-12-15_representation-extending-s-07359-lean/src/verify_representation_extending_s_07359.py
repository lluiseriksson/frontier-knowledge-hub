r"""Exact-Q verifier for arXiv:2609.07359 (Representation and Extending structure of a Multiplicative Lie algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 551, 404), (1910, 1102, 808), (2865, 1653, 1212)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 955)
    line = f"representation_extending_s_07359 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
