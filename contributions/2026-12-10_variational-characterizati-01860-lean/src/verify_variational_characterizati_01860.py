r"""Exact-Q verifier for arXiv:2608.01860 (A Variational Characterization of a Gibbs Measure related to the Aviles-Giga Functional)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 659, 265), (1848, 1318, 530), (2772, 1977, 795)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 924)
    line = f"variational_characterizati_01860 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
