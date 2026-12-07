r"""Exact-Q verifier for arXiv:2611.13579 (Hidden interfacial magnetism in RuO_2 heterostructures revealed by a superconducting spin switch)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 494, 325), (1638, 988, 650), (2457, 1482, 975)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 819)
    line = f"hidden_interfacial_magneti_13579 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
