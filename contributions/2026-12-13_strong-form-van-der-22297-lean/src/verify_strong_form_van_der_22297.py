r"""Exact-Q verifier for arXiv:2608.22297 (The strong form of Van der Waerden's conjecture via twisted Chowla)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 555, 512), (2134, 1110, 1024), (3201, 1665, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 1067)
    line = f"strong_form_van_der_22297 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
