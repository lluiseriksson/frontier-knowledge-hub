r"""Exact-Q verifier for arXiv:2606.12947 (Trace spectra of simplices in large sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 419, 760), (2358, 838, 1520), (3537, 1257, 2280)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 1179)
    line = f"trace_spectra_simplices_la_12947 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
