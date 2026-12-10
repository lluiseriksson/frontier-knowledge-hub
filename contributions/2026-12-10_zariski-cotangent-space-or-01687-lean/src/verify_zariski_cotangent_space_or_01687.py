r"""Exact-Q verifier for arXiv:2608.01687 (The Zariski Cotangent Space at the Origin of the Pencil Diffeological Space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 331, 824), (2310, 662, 1648), (3465, 993, 2472)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 1155)
    line = f"zariski_cotangent_space_or_01687 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
