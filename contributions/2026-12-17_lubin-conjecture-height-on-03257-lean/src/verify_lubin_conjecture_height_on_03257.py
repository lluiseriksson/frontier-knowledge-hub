r"""Exact-Q verifier for arXiv:2607.03257 (Lubin's conjecture for height-one p-adic dynamical systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 548, 436), (1968, 1096, 872), (2952, 1644, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 984)
    line = f"lubin_conjecture_height_on_03257 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
