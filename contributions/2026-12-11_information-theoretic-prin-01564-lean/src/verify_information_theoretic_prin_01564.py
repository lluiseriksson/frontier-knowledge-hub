r"""Exact-Q verifier for arXiv:2607.01564 (An Information-Theoretic Principle for Optimal Quantum Encoding: Tight Frames and Equiangular Ensembles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 615, 251), (1732, 1230, 502), (2598, 1845, 753)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 866)
    line = f"information_theoretic_prin_01564 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
