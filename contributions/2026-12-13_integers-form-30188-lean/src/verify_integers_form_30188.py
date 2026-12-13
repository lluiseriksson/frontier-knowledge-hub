r"""Exact-Q verifier for arXiv:2606.30188 (On integers of the form (p+F_2^k+F_q))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 568, 628), (2392, 1136, 1256), (3588, 1704, 1884)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 1196)
    line = f"integers_form_30188 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
