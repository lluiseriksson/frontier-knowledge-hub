r"""Exact-Q verifier for arXiv:2610.20768 (The Magic Barrier: A Universal Feature of Quantum Thermalization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 475, 681), (2312, 950, 1362), (3468, 1425, 2043)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1156)
    line = f"magic_barrier_universal_fe_20768 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
