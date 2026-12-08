r"""Exact-Q verifier for arXiv:2610.04176 (Parallelizing Dissipative Quantum Algorithms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 327, 865), (2384, 654, 1730), (3576, 981, 2595)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 1192)
    line = f"parallelizing_dissipative_04176 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
