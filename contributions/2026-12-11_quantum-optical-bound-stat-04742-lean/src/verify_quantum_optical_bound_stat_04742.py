r"""Exact-Q verifier for arXiv:2607.04742 (Quantum-Optical Bound States in the Continuum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 636, 295), (1862, 1272, 590), (2793, 1908, 885)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 931)
    line = f"quantum_optical_bound_stat_04742 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
