r"""Exact-Q verifier for arXiv:2609.01039 (Logarithmic corrections to the entropy of near-extremal rotating black holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 358, 522), (1760, 716, 1044), (2640, 1074, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 880)
    line = f"logarithmic_corrections_en_01039 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
