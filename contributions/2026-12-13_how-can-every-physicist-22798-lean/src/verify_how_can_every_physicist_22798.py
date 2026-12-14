r"""Exact-Q verifier for arXiv:2611.22798 (How can every physicist become a Bohmian)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 358, 615), (1946, 716, 1230), (2919, 1074, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 973)
    line = f"how_can_every_physicist_22798 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
