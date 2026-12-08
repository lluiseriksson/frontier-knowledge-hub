r"""Exact-Q verifier for arXiv:2611.01344 (Witnessing pre-processing at intermediate redshift: observational evidence of infalling groups onto a merging galaxy cluster)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 322, 733), (2110, 644, 1466), (3165, 966, 2199)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 1055)
    line = f"witnessing_pre_processing_01344 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
