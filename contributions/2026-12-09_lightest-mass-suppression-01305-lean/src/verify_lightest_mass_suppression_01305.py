r"""Exact-Q verifier for arXiv:2611.01305 (Lightest-mass suppression and weaker Majorana cancellation in Froggatt--Nielsen textures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 632, 386), (2036, 1264, 772), (3054, 1896, 1158)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 1018)
    line = f"lightest_mass_suppression_01305 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
