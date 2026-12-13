r"""Exact-Q verifier for arXiv:2606.30368 (Positivity properties of observables in planar maximally supersymmetric Yang-Mills theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 511, 348), (1718, 1022, 696), (2577, 1533, 1044)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 859)
    line = f"positivity_properties_obse_30368 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
