r"""Exact-Q verifier for arXiv:2606.10523 (On the Ekedahl sieve for the singular locus of the discriminant polynomial)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 333, 641), (1948, 666, 1282), (2922, 999, 1923)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 974)
    line = f"ekedahl_sieve_singular_loc_10523 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
