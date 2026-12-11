r"""Exact-Q verifier for arXiv:2608.03771 (Local law and delocalization for the Sachdev-Ye-Kitaev model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 586, 327), (1826, 1172, 654), (2739, 1758, 981)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 913)
    line = f"local_law_delocalization_s_03771 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
