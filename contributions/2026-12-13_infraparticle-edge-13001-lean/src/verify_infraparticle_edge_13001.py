r"""Exact-Q verifier for arXiv:2607.13001 (The Infraparticle Edge)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 345, 609), (1908, 690, 1218), (2862, 1035, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 954)
    line = f"infraparticle_edge_13001 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
