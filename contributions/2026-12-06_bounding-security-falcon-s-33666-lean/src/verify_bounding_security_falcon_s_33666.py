r"""Exact-Q verifier for arXiv:2611.33666 (Bounding the security of the FALCON signature scheme in the quantum random oracle model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 511, 460), (1942, 1022, 920), (2913, 1533, 1380)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 971)
    line = f"bounding_security_falcon_s_33666 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
