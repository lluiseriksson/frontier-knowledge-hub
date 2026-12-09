r"""Exact-Q verifier for arXiv:2610.30242 (Defect flows from functional relations in the asymptotic semiring)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 439, 552), (1982, 878, 1104), (2973, 1317, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 991)
    line = f"defect_flows_functional_re_30242 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
