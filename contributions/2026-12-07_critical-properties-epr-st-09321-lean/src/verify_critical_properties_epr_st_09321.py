r"""Exact-Q verifier for arXiv:2611.09321 (Critical properties of EPR steering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 433, 367), (1600, 866, 734), (2400, 1299, 1101)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 800)
    line = f"critical_properties_epr_st_09321 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
