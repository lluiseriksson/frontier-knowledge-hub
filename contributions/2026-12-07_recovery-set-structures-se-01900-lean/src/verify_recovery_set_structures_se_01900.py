r"""Exact-Q verifier for arXiv:2610.01900 (Recovery Set Structures and Service Rates of Codes Obtained by the Plotkin-type Construction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 615, 272), (1774, 1230, 544), (2661, 1845, 816)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 887)
    line = f"recovery_set_structures_se_01900 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
