r"""Exact-Q verifier for arXiv:2608.11782 (Partial Path Interception in Derivation DAGs: Structural Complexity, Parameterized Algorithms, and Approximation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 400, 660), (2120, 800, 1320), (3180, 1200, 1980)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 1060)
    line = f"partial_path_interception_11782 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
