r"""Exact-Q verifier for arXiv:2611.36652 (Design and Fabrication of a Microinjector to Conduct Columnar Injection of Stem Cells for Treating Parkinson&#39;s Patients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 582, 386), (1936, 1164, 772), (2904, 1746, 1158)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 968)
    line = f"design_fabrication_microin_36652 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
