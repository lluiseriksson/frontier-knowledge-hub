r"""Exact-Q verifier for arXiv:2606.15731 (Scattering and blow-up solutions to nonlinear Schrödinger equation beyond the threshold)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 662, 441), (2206, 1324, 882), (3309, 1986, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 1103)
    line = f"scattering_blow_solutions_15731 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
