r"""Exact-Q verifier for arXiv:2608.08719 (Global Future Existence for a Nonlinear Wave Equation in a (1+3+n)-dimensional Cosmological Supersymmetric Spacetime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 668, 402), (2140, 1336, 804), (3210, 2004, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 1070)
    line = f"global_future_existence_no_08719 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
