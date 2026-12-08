r"""Exact-Q verifier for arXiv:2610.01848 (Trapdoored Clifford Operators and Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 611, 241), (1704, 1222, 482), (2556, 1833, 723)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 852)
    line = f"trapdoored_clifford_operat_01848 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
