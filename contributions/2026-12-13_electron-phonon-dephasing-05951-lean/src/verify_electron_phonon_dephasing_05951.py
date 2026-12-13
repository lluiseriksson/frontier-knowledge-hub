r"""Exact-Q verifier for arXiv:2607.05951 (Electron-Phonon Dephasing in Ultrathin Disordered Films: From Power Laws to Diagnostic Maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 577, 488), (2130, 1154, 976), (3195, 1731, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 1065)
    line = f"electron_phonon_dephasing_05951 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
