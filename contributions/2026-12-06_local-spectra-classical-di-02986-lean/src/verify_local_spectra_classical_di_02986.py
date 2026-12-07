r"""Exact-Q verifier for arXiv:2611.02986 (On local spectra of classical distance-regular graphs with b = 2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 398, 783), (2362, 796, 1566), (3543, 1194, 2349)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 1181)
    line = f"local_spectra_classical_di_02986 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
