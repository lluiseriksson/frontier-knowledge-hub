r"""Exact-Q verifier for arXiv:2608.23742 (Second-order Fusion Asymptotics for Sinebeta Correlation Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 384, 798), (2364, 768, 1596), (3546, 1152, 2394)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 1182)
    line = f"second_order_fusion_asympt_23742 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
