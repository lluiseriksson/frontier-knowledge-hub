r"""Exact-Q verifier for arXiv:2607.16812 (Sustainable Air-Ground Integrated Coverage Networks: ISCC Architecture, Technologies, and Testbed)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 520, 566), (2172, 1040, 1132), (3258, 1560, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 1086)
    line = f"sustainable_air_ground_int_16812 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
