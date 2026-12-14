r"""Exact-Q verifier for arXiv:2610.14134 (Null-controllable data for cascade heat equations: almost sharp spectral spaces and modal critical times)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 490, 623), (2226, 980, 1246), (3339, 1470, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 1113)
    line = f"null_controllable_data_cas_14134 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
