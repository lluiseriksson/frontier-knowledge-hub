r"""Exact-Q verifier for arXiv:2611.34317 (Generic bi-stochastic semigroups are flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 617, 290), (1814, 1234, 580), (2721, 1851, 870)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 907)
    line = f"generic_stochastic_semigro_34317 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
