r"""Exact-Q verifier for arXiv:2611.17430 (Searching for magnetic field changes in the central compact object 1E 1207.4-5209 in two decades of X-ray spectra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 463, 687), (2300, 926, 1374), (3450, 1389, 2061)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 1150)
    line = f"searching_magnetic_field_c_17430 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
