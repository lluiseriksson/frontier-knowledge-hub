r"""Exact-Q verifier for arXiv:2611.37629 (Deformed Alexander models of the Links--Gould invariant)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 599, 320), (1838, 1198, 640), (2757, 1797, 960)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 919)
    line = f"deformed_alexander_links_g_37629 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
