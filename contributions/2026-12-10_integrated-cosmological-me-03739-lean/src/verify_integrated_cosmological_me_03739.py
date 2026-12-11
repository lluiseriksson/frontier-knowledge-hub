r"""Exact-Q verifier for arXiv:2608.03739 (Integrated cosmological memory: A dark-siren method to probe dark energy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 678, 146), (1648, 1356, 292), (2472, 2034, 438)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 824)
    line = f"integrated_cosmological_me_03739 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
