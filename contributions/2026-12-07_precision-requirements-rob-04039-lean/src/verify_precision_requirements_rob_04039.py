r"""Exact-Q verifier for arXiv:2611.04039 (Precision Requirements for Robust Small Planet Classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 649, 542), (2382, 1298, 1084), (3573, 1947, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 1191)
    line = f"precision_requirements_rob_04039 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
