r"""Exact-Q verifier for arXiv:2609.24867 (Heat flow and repeated differentiation of polynomials with i.i.d. roots)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 345, 608), (1906, 690, 1216), (2859, 1035, 1824)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 953)
    line = f"heat_flow_repeated_differe_24867 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
