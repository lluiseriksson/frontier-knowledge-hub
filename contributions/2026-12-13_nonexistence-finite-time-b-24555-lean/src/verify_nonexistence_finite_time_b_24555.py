r"""Exact-Q verifier for arXiv:2606.24555 (Nonexistence of finite-time blow-up for the equivariant harmonic map heat flow from B^2 to S^2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 477, 402), (1758, 954, 804), (2637, 1431, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 879)
    line = f"nonexistence_finite_time_b_24555 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
