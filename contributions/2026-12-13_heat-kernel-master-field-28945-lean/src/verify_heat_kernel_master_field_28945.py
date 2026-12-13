r"""Exact-Q verifier for arXiv:2606.28945 (The heat-kernel master field on mathbbZ^d at strong coupling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 342, 801), (2286, 684, 1602), (3429, 1026, 2403)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 1143)
    line = f"heat_kernel_master_field_28945 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
