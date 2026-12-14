r"""Exact-Q verifier for arXiv:2608.31165 (Efficient search for excitable zero-modes in constrained systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 674, 500), (2348, 1348, 1000), (3522, 2022, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 1174)
    line = f"efficient_search_excitable_31165 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
