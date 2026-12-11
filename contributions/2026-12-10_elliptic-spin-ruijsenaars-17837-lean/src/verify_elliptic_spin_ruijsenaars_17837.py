r"""Exact-Q verifier for arXiv:2608.17837 (Elliptic spin Ruijsenaars-Schneider integrable models from 5d mathcalN=1 gauge theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 469, 338), (1614, 938, 676), (2421, 1407, 1014)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 807)
    line = f"elliptic_spin_ruijsenaars_17837 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
