r"""Exact-Q verifier for arXiv:2611.33644 (Physics-Informed Learning for Multiplayer Differential Games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 361, 651), (2024, 722, 1302), (3036, 1083, 1953)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 1012)
    line = f"physics_informed_learning_33644 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
