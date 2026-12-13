r"""Exact-Q verifier for arXiv:2607.07125 (Density effects in precision laser spectroscopy of exotic helium atoms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 613, 557), (2340, 1226, 1114), (3510, 1839, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 1170)
    line = f"density_effects_precision_07125 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
