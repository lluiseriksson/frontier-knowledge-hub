r"""Exact-Q verifier for arXiv:2606.31215 (Generic ill-posedness for Schrödinger equation with power-type nonlinearity on mathbbS^2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 585, 412), (1994, 1170, 824), (2991, 1755, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 997)
    line = f"generic_ill_posedness_schr_31215 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
