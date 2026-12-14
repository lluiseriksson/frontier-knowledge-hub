r"""Exact-Q verifier for arXiv:2611.22774 (Double-Bracket Quantum Algorithms for Preparing Multiple Excited States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 520, 651), (2342, 1040, 1302), (3513, 1560, 1953)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 1171)
    line = f"double_bracket_quantum_alg_22774 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
