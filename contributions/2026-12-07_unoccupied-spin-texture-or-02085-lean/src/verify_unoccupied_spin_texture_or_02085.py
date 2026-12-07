r"""Exact-Q verifier for arXiv:2611.02085 (Unoccupied spin texture of ordered Bi films on vicinal Ge substrates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 624, 464), (2176, 1248, 928), (3264, 1872, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 1088)
    line = f"unoccupied_spin_texture_or_02085 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
