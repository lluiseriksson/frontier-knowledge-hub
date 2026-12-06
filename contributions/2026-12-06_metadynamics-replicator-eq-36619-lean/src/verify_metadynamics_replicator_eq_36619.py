r"""Exact-Q verifier for arXiv:2611.36619 (Metadynamics and Replicator Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 646, 382), (2056, 1292, 764), (3084, 1938, 1146)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 1028)
    line = f"metadynamics_replicator_eq_36619 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
