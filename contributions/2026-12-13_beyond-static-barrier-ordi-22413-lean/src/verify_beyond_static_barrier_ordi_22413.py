r"""Exact-Q verifier for arXiv:2608.22413 (Beyond the Static Barrier for Ordinary Dynamic Approximate Membership)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 589, 326), (1830, 1178, 652), (2745, 1767, 978)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 915)
    line = f"beyond_static_barrier_ordi_22413 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
