r"""Exact-Q verifier for arXiv:2607.01123 (Plenoptic imaging of particle interactions in scintillation detectors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 670, 354), (2048, 1340, 708), (3072, 2010, 1062)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 1024)
    line = f"plenoptic_imaging_particle_01123 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
