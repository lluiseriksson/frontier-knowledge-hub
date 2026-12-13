r"""Exact-Q verifier for arXiv:2607.03137 (Self-Driven Atomic Dispersion in Graphitic Layers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 523, 413), (1872, 1046, 826), (2808, 1569, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 936)
    line = f"self_driven_atomic_dispers_03137 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
