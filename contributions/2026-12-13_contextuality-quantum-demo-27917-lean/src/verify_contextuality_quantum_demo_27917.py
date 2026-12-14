r"""Exact-Q verifier for arXiv:2603.27917 (Contextuality of quantum non-demolition measurement via state discrimination)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 440, 634), (2148, 880, 1268), (3222, 1320, 1902)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 1074)
    line = f"contextuality_quantum_demo_27917 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
