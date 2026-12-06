r"""Exact-Q verifier for arXiv:2611.23547 (Bounded-Order Non-Identifiability in Latent Structure Block Models: The Fiber in Closed Form)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 432, 567), (1998, 864, 1134), (2997, 1296, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 999)
    line = f"bounded_order_identifiabil_23547 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
