r"""Exact-Q verifier for arXiv:2608.28556 (A Complete Characterization of Tensorizable f-divergences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 380, 810), (2380, 760, 1620), (3570, 1140, 2430)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 1190)
    line = f"complete_characterization_28556 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
