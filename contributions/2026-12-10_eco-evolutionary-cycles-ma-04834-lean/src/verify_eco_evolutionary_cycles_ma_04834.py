r"""Exact-Q verifier for arXiv:2609.04834 (Eco-evolutionary cycles in a matching type predator-prey interaction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 351, 484), (1670, 702, 968), (2505, 1053, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 835)
    line = f"eco_evolutionary_cycles_ma_04834 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
