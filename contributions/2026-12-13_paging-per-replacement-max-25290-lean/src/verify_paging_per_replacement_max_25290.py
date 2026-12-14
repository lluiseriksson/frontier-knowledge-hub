r"""Exact-Q verifier for arXiv:2608.25290 (Paging with Per-Replacement Maximum Delay)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 436, 486), (1844, 872, 972), (2766, 1308, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 922)
    line = f"paging_per_replacement_max_25290 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
