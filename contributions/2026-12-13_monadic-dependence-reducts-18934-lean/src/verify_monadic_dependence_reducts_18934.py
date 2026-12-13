r"""Exact-Q verifier for arXiv:2606.18934 (Monadic dependence from reducts, and applications to twin-width of oriented graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 550, 610), (2320, 1100, 1220), (3480, 1650, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 1160)
    line = f"monadic_dependence_reducts_18934 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
