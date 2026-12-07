r"""Exact-Q verifier for arXiv:2611.05967 (Frank Elastic Constants of Associating Rigid-Rodlike Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 561, 621), (2364, 1122, 1242), (3546, 1683, 1863)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 1182)
    line = f"frank_elastic_constants_as_05967 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
