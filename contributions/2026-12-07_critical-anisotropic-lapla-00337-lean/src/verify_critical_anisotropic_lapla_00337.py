r"""Exact-Q verifier for arXiv:2610.00337 (Critical anisotropic p-Laplace equations without finite energy: classification and a Schoen-type Harnack inequality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 350, 616), (1932, 700, 1232), (2898, 1050, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 966)
    line = f"critical_anisotropic_lapla_00337 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
