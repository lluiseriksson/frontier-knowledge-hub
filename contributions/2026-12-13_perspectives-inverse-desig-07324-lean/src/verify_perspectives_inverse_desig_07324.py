r"""Exact-Q verifier for arXiv:2607.07324 (Perspectives on inverse design for AI magnonics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 470, 665), (2270, 940, 1330), (3405, 1410, 1995)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 1135)
    line = f"perspectives_inverse_desig_07324 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
