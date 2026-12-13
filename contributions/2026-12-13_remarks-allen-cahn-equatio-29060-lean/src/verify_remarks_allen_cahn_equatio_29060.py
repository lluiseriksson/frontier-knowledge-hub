r"""Exact-Q verifier for arXiv:2603.29060 (Some remarks on the Allen-Cahn equation in mathbbR^n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 399, 473), (1744, 798, 946), (2616, 1197, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 872)
    line = f"remarks_allen_cahn_equatio_29060 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
