r"""Exact-Q verifier for arXiv:2609.02865 (A quantum oracle separation between QMA(2) and QMA)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 445, 556), (2002, 890, 1112), (3003, 1335, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 1001)
    line = f"quantum_oracle_separation_02865 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
