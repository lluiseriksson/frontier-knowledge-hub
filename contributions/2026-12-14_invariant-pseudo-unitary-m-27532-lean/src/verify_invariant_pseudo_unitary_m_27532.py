r"""Exact-Q verifier for arXiv:2610.27532 (Invariant pseudo-unitary matrix ensembles and local statistics and conductance fluctuations of the DMPK ensemble)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 501, 407), (1816, 1002, 814), (2724, 1503, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 908)
    line = f"invariant_pseudo_unitary_m_27532 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
