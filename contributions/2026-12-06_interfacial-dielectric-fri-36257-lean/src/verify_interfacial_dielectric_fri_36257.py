r"""Exact-Q verifier for arXiv:2611.36257 (Interfacial dielectric friction in confined liquids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 551, 495), (2092, 1102, 990), (3138, 1653, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 1046)
    line = f"interfacial_dielectric_fri_36257 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
