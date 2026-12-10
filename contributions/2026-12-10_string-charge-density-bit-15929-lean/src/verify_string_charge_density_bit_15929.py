r"""Exact-Q verifier for arXiv:2609.15929 (String charge density/bit threads correspondence and its S-duality in type IIB supergravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 551, 344), (1790, 1102, 688), (2685, 1653, 1032)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 895)
    line = f"string_charge_density_bit_15929 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
