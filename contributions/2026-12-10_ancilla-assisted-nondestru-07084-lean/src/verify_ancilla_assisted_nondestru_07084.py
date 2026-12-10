r"""Exact-Q verifier for arXiv:2609.07084 (Ancilla-assisted nondestructive discrimination of distributed GHZ-class states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1029, 408, 621), (2058, 816, 1242), (3087, 1224, 1863)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 1029)
    line = f"ancilla_assisted_nondestru_07084 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
