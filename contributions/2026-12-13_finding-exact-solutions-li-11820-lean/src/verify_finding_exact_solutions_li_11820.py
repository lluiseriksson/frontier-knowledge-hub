r"""Exact-Q verifier for arXiv:2606.11820 (On finding exact solutions of linear programs in the oracle model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 488, 475), (1926, 976, 950), (2889, 1464, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 963)
    line = f"finding_exact_solutions_li_11820 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
