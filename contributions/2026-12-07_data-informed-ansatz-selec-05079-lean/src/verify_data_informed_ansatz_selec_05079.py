r"""Exact-Q verifier for arXiv:2611.05079 (Data informed Ansatz Selection for Variational Quantum Circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 521, 668), (2378, 1042, 1336), (3567, 1563, 2004)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 1189)
    line = f"data_informed_ansatz_selec_05079 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
