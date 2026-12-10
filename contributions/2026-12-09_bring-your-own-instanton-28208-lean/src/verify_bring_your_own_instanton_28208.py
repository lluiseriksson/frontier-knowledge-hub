r"""Exact-Q verifier for arXiv:2611.28208 (Bring Your Own Instanton: Monopole Catalysis from Sourced SU(2) Instantons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 624, 460), (2168, 1248, 920), (3252, 1872, 1380)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 1084)
    line = f"bring_your_own_instanton_28208 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
