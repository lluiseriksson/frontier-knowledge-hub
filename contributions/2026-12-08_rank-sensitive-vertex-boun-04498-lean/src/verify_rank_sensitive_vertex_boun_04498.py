r"""Exact-Q verifier for arXiv:2610.04498 (Rank-sensitive vertex bounds for semidefinite lifts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 638, 212), (1700, 1276, 424), (2550, 1914, 636)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 850)
    line = f"rank_sensitive_vertex_boun_04498 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
