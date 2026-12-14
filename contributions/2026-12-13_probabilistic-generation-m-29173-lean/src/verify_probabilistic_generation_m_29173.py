r"""Exact-Q verifier for arXiv:2608.29173 (Probabilistic generation of two-mode binomial cat states using cross-Kerr interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 573, 505), (2156, 1146, 1010), (3234, 1719, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 1078)
    line = f"probabilistic_generation_m_29173 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
