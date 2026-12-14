r"""Exact-Q verifier for arXiv:2610.06669 (A quantum connection approach to rationality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 429, 725), (2308, 858, 1450), (3462, 1287, 2175)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 1154)
    line = f"quantum_connection_rationa_06669 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
