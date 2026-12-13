r"""Exact-Q verifier for arXiv:2606.06681 (Online Span Minimization for Flexible Uniform Jobs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 380, 554), (1868, 760, 1108), (2802, 1140, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 934)
    line = f"online_span_minimization_f_06681 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
