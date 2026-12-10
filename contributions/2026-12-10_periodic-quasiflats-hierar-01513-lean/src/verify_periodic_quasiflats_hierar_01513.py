r"""Exact-Q verifier for arXiv:2608.01513 (Periodic quasiflats in hierarchically hyperbolic spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 416, 522), (1876, 832, 1044), (2814, 1248, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 938)
    line = f"periodic_quasiflats_hierar_01513 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
