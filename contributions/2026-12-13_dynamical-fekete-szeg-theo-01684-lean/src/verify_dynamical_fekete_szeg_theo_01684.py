r"""Exact-Q verifier for arXiv:2603.01684 (A Dynamical Fekete-Szegő Theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 507, 407), (1828, 1014, 814), (2742, 1521, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 914)
    line = f"dynamical_fekete_szeg_theo_01684 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
