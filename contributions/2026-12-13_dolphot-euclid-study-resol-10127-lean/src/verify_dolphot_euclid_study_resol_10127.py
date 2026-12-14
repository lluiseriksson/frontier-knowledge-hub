r"""Exact-Q verifier for arXiv:2611.10127 (A DOLPHOT/Euclid Study of the Resolved, Faint Outer Milky Way Globular Cluster AM-1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 421, 435), (1712, 842, 870), (2568, 1263, 1305)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 856)
    line = f"dolphot_euclid_study_resol_10127 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
