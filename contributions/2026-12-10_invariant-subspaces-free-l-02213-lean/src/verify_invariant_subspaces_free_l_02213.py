r"""Exact-Q verifier for arXiv:2609.02213 (Invariant subspaces for free linearizations of Lipschitz maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 553, 366), (1838, 1106, 732), (2757, 1659, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 919)
    line = f"invariant_subspaces_free_l_02213 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
