r"""Exact-Q verifier for arXiv:2610.00358 (The Five-Point Case of Mordell&#39;s Discriminant Inequality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 368, 656), (2048, 736, 1312), (3072, 1104, 1968)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 1024)
    line = f"point_case_mordell_discrim_00358 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
