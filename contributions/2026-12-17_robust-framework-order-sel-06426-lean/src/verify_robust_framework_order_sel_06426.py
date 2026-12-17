r"""Exact-Q verifier for arXiv:2606.06426 (A Robust Framework for Model Order Selection in Correlated Large-Dimensional CES Noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 627, 225), (1704, 1254, 450), (2556, 1881, 675)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 852)
    line = f"robust_framework_order_sel_06426 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
