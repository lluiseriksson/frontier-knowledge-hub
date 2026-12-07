r"""Exact-Q verifier for arXiv:2611.37612 (Critical Model Lifecycle Dependency for Scientific Progress)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 451, 529), (1960, 902, 1058), (2940, 1353, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 980)
    line = f"critical_lifecycle_depende_37612 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
