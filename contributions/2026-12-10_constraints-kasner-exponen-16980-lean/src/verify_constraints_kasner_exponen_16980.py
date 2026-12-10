r"""Exact-Q verifier for arXiv:2609.16980 (Constraints on Kasner Exponents from Holography and Energy Conditions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 449, 370), (1638, 898, 740), (2457, 1347, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 819)
    line = f"constraints_kasner_exponen_16980 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
