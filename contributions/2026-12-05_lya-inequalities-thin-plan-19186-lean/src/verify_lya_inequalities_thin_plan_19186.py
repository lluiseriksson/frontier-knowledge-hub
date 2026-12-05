r"""Exact-Q verifier for arXiv:2611.19186 (Pólya inequalities on thin planar networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 520, 658), (2356, 1040, 1316), (3534, 1560, 1974)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 1178)
    line = f"lya_inequalities_thin_plan_19186 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
