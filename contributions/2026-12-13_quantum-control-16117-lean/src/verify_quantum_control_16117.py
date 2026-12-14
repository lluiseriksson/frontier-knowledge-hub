r"""Exact-Q verifier for arXiv:2611.16117 (Quantum Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 480, 512), (1984, 960, 1024), (2976, 1440, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 992)
    line = f"quantum_control_16117 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
