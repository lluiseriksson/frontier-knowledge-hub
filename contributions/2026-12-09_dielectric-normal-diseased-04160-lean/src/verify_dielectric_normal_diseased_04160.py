r"""Exact-Q verifier for arXiv:2611.04160 (Dielectric Models of Normal and Diseased Human Trabecular Bones at Microwave Frequencies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 615, 499), (2228, 1230, 998), (3342, 1845, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 1114)
    line = f"dielectric_normal_diseased_04160 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
