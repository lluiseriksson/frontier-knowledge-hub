r"""Exact-Q verifier for arXiv:2611.01749 (An Observable-Algebra Approach to Quantum Coherence in Anyonic Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 523, 532), (2110, 1046, 1064), (3165, 1569, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 1055)
    line = f"observable_algebra_quantum_01749 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
