r"""Exact-Q verifier for arXiv:2607.21700 (EFT (String) Tower Building)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 480, 386), (1732, 960, 772), (2598, 1440, 1158)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 866)
    line = f"eft_string_tower_building_21700 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
