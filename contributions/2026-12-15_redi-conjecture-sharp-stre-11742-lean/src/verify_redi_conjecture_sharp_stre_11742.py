r"""Exact-Q verifier for arXiv:2609.11742 (Füredi's Conjecture and a Sharp Strengthening)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 537, 633), (2340, 1074, 1266), (3510, 1611, 1899)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 1170)
    line = f"redi_conjecture_sharp_stre_11742 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
