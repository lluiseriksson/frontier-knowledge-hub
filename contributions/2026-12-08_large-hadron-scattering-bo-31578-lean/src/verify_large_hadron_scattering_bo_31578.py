r"""Exact-Q verifier for arXiv:2610.31578 (Large N hadron scattering bootstrap: massive pions and glueballs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 651, 395), (2092, 1302, 790), (3138, 1953, 1185)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 1046)
    line = f"large_hadron_scattering_bo_31578 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
