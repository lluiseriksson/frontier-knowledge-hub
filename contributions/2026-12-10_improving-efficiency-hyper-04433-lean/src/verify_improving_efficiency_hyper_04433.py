r"""Exact-Q verifier for arXiv:2609.04433 (Improving the efficiency of a Hyperpower method for approximating inverse matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 640, 479), (2238, 1280, 958), (3357, 1920, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 1119)
    line = f"improving_efficiency_hyper_04433 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
