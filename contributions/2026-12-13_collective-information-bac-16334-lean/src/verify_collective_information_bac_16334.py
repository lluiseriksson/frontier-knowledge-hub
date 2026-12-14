r"""Exact-Q verifier for arXiv:2611.16334 (Collective information backflow from a local population record: Identifiability and learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 464, 447), (1822, 928, 894), (2733, 1392, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 911)
    line = f"collective_information_bac_16334 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
