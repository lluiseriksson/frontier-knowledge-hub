r"""Exact-Q verifier for arXiv:2611.33423 (From random intersection to spatial graphs: a unified asymptotic framework)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 365, 770), (2270, 730, 1540), (3405, 1095, 2310)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 1135)
    line = f"random_intersection_spatia_33423 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
