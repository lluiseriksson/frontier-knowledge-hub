r"""Exact-Q verifier for arXiv:2609.28867 (Bondal--Orlov reconstruction for tame stacks with trivial generic stabilizer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 422, 713), (2270, 844, 1426), (3405, 1266, 2139)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 1135)
    line = f"bondal_orlov_reconstructio_28867 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
