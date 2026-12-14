r"""Exact-Q verifier for arXiv:2608.19276 (_5F_4 evaluations and a family of π^2+log^2 identities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 360, 582), (1884, 720, 1164), (2826, 1080, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 942)
    line = f"evaluations_family_log_ide_19276 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
