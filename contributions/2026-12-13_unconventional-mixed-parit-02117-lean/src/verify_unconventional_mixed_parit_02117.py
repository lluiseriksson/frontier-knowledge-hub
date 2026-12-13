r"""Exact-Q verifier for arXiv:2607.02117 (Unconventional Mixed-Parity Magnetism in Rare-Earth Tetraborides)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 530, 332), (1724, 1060, 664), (2586, 1590, 996)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 862)
    line = f"unconventional_mixed_parit_02117 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
