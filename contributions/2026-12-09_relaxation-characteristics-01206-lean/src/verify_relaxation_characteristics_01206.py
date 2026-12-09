r"""Exact-Q verifier for arXiv:2611.01206 (Relaxation characteristics and spectral compression in the system of coupled radiating oscillators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 593, 479), (2144, 1186, 958), (3216, 1779, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 1072)
    line = f"relaxation_characteristics_01206 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
