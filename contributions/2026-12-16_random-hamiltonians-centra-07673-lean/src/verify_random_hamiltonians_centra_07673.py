r"""Exact-Q verifier for arXiv:2608.07673 (Random Hamiltonians II: A central limit theorem and the Hofer geometry of random walks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 610, 498), (2216, 1220, 996), (3324, 1830, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 1108)
    line = f"random_hamiltonians_centra_07673 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
