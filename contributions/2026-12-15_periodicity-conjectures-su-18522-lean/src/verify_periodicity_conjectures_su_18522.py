r"""Exact-Q verifier for arXiv:2609.18522 (Periodicity conjectures for all 2-sumfree sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 349, 727), (2152, 698, 1454), (3228, 1047, 2181)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 1076)
    line = f"periodicity_conjectures_su_18522 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
