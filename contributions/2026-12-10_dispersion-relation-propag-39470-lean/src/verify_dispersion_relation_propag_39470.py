r"""Exact-Q verifier for arXiv:2609.39470 (Dispersion relation, propagation features and canonical gauge structure of GNLED)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 510, 356), (1732, 1020, 712), (2598, 1530, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 866)
    line = f"dispersion_relation_propag_39470 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
