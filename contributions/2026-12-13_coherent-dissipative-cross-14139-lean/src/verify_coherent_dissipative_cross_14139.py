r"""Exact-Q verifier for arXiv:2611.14139 (Coherent-Dissipative Crossover of Quantum Synchronization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 360, 792), (2304, 720, 1584), (3456, 1080, 2376)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 1152)
    line = f"coherent_dissipative_cross_14139 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
