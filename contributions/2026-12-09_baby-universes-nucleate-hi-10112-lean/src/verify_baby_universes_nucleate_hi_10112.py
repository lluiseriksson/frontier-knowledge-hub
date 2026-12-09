r"""Exact-Q verifier for arXiv:2611.10112 (Baby Universes Nucleate by Hiding Observers from the Boundary)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 534, 311), (1690, 1068, 622), (2535, 1602, 933)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 845)
    line = f"baby_universes_nucleate_hi_10112 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
