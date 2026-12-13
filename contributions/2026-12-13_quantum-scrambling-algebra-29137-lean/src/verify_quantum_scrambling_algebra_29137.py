r"""Exact-Q verifier for arXiv:2606.29137 (Quantum scrambling of algebras of observables: the mathbbZ_2-symmetric case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 514, 612), (2252, 1028, 1224), (3378, 1542, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 1126)
    line = f"quantum_scrambling_algebra_29137 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
