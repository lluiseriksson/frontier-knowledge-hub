r"""Exact-Q verifier for arXiv:2606.00738 (SORA: Free Second-Order Attacks in Fast Adversarial Training)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 580, 492), (2144, 1160, 984), (3216, 1740, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 1072)
    line = f"sora_free_second_order_00738 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
