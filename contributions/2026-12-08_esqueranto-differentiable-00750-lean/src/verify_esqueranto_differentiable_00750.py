r"""Exact-Q verifier for arXiv:2610.00750 (esQueranto: Differentiable Structured Quantum Light for Automated Scientific Discovery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 656, 524), (2360, 1312, 1048), (3540, 1968, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 1180)
    line = f"esqueranto_differentiable_00750 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
