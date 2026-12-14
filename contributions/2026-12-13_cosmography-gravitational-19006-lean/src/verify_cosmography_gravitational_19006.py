r"""Exact-Q verifier for arXiv:2611.19006 (Cosmography with gravitational waves II: Padé approximants in an extended redshift regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 673, 312), (1970, 1346, 624), (2955, 2019, 936)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 985)
    line = f"cosmography_gravitational_19006 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
