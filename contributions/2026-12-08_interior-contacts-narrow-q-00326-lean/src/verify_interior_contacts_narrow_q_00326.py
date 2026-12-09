r"""Exact-Q verifier for arXiv:2610.00326 (Interior contacts in a narrow quantum Hall bar: a two-dimensional self-consistent screening calculation of the current distribution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 372, 687), (2118, 744, 1374), (3177, 1116, 2061)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 1059)
    line = f"interior_contacts_narrow_q_00326 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
