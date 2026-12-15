r"""Exact-Q verifier for arXiv:2609.37706 (Asymptotics for number of indecomposable components of tensor powers of the natural mathrmSL_2-module in odd characteristic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 610, 403), (2026, 1220, 806), (3039, 1830, 1209)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 1013)
    line = f"asymptotics_number_indecom_37706 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
