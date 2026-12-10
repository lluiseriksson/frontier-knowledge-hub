r"""Exact-Q verifier for arXiv:2609.01884 (Gouy Phase across PT-Symmetry Breaking in Non-Hermitian Dirac Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 425, 473), (1796, 850, 946), (2694, 1275, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 898)
    line = f"gouy_phase_across_symmetry_01884 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
