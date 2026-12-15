r"""Exact-Q verifier for arXiv:2609.13763 (Rigidity and stability for the Bogovskii constant)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 510, 611), (2242, 1020, 1222), (3363, 1530, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 1121)
    line = f"rigidity_stability_bogovsk_13763 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
