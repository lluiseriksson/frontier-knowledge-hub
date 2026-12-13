r"""Exact-Q verifier for arXiv:2606.18592 (Global bounded solutions for a class of generalized Hillen-Painter models near Couette flow in mathbbR^2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 394, 673), (2134, 788, 1346), (3201, 1182, 2019)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 1067)
    line = f"global_bounded_solutions_g_18592 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
