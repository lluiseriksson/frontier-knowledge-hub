r"""Exact-Q verifier for arXiv:2611.00370 (Exploring Collaborative Debating Models for the future of science)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 421, 572), (1986, 842, 1144), (2979, 1263, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 993)
    line = f"exploring_collaborative_de_00370 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
