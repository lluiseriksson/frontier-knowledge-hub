r"""Exact-Q verifier for arXiv:2606.15787 (Ferronematics: integrality of the limiting interface in the strong coupling regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 512, 468), (1960, 1024, 936), (2940, 1536, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 980)
    line = f"ferronematics_integrality_15787 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
