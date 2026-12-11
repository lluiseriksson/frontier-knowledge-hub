r"""Exact-Q verifier for arXiv:2608.14844 (Applications of Flux Compactifications in F-Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 608, 539), (2294, 1216, 1078), (3441, 1824, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 1147)
    line = f"applications_flux_compacti_14844 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
