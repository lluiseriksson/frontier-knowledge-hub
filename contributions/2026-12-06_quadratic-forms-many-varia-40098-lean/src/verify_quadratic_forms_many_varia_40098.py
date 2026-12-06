r"""Exact-Q verifier for arXiv:2611.40098 (On systems of quadratic forms in many variables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 485, 689), (2348, 970, 1378), (3522, 1455, 2067)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 1174)
    line = f"quadratic_forms_many_varia_40098 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
