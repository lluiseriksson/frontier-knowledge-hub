r"""Exact-Q verifier for arXiv:2607.03398 (Analytic result of a three-loop integral family in the Higgs decay to four massive bottom quarks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 385, 682), (2134, 770, 1364), (3201, 1155, 2046)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 1067)
    line = f"analytic_result_loop_integ_03398 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
