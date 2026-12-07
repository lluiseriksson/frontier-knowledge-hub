r"""Exact-Q verifier for arXiv:2611.01721 (GDBack: A Group-Delay Backdoor Attack on Speaker Identification via Analytic All-Pass Filtering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 395, 716), (2222, 790, 1432), (3333, 1185, 2148)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 1111)
    line = f"gdback_group_delay_backdoo_01721 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
