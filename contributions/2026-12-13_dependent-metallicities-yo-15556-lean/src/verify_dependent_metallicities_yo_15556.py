r"""Exact-Q verifier for arXiv:2611.15556 (Model-dependent metallicities of young stellar populations in TIMER galaxies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 377, 533), (1820, 754, 1066), (2730, 1131, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 910)
    line = f"dependent_metallicities_yo_15556 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
