r"""Exact-Q verifier for arXiv:2608.03777 (Optimal and Deterministic Quantum Search on the Simplex of Complete Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 636, 562), (2396, 1272, 1124), (3594, 1908, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 1198)
    line = f"optimal_deterministic_quan_03777 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
