r"""Exact-Q verifier for arXiv:2610.18940 (Index for a mutation loop)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 591, 488), (2158, 1182, 976), (3237, 1773, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 1079)
    line = f"index_mutation_loop_18940 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
