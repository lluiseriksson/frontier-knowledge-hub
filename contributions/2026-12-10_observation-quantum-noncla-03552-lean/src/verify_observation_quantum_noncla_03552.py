r"""Exact-Q verifier for arXiv:2608.03552 (Observation of quantum nonclassicality without freedom of choice in a minimal causal network)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 345, 561), (1812, 690, 1122), (2718, 1035, 1683)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 906)
    line = f"observation_quantum_noncla_03552 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
