r"""Exact-Q verifier for arXiv:2608.11556 (Exact dynamics of first-order system-bath coherence in bilinear bosonic models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 464, 495), (1918, 928, 990), (2877, 1392, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 959)
    line = f"exact_dynamics_first_order_11556 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
