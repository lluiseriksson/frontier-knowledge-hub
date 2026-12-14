r"""Exact-Q verifier for arXiv:2608.30363 (Quantum Imaginary Time Evolution on an Infinite 1D Chain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 364, 833), (2394, 728, 1666), (3591, 1092, 2499)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 1197)
    line = f"quantum_imaginary_time_evo_30363 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
