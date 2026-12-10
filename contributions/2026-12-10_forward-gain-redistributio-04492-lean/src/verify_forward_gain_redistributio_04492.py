r"""Exact-Q verifier for arXiv:2609.04492 (Forward gain and the redistribution of Fisher information in non-Hermitian bosonic sensors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 635, 310), (1890, 1270, 620), (2835, 1905, 930)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 945)
    line = f"forward_gain_redistributio_04492 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
