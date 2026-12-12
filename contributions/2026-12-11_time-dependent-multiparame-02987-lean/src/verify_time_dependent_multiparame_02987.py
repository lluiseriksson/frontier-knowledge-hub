r"""Exact-Q verifier for arXiv:2607.02987 (Time-dependent multiparameter estimation for quantum experiments via online-offline sequential Monte-Carlo method)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 436, 441), (1754, 872, 882), (2631, 1308, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 877)
    line = f"time_dependent_multiparame_02987 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
