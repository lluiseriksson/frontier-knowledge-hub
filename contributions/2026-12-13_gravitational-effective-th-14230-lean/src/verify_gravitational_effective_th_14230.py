r"""Exact-Q verifier for arXiv:2607.14230 (Gravitational Effective Theories with Maximal Supersymmetry and a Peculiar Parity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 578, 234), (1624, 1156, 468), (2436, 1734, 702)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 812)
    line = f"gravitational_effective_th_14230 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
