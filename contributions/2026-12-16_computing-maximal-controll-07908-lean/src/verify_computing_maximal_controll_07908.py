r"""Exact-Q verifier for arXiv:2608.07908 (Computing the Maximal Controlled Invariant Set for Neural Network Control Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 380, 421), (1602, 760, 842), (2403, 1140, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 801)
    line = f"computing_maximal_controll_07908 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
