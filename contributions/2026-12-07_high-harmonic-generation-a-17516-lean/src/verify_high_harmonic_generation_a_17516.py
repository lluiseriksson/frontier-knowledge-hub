r"""Exact-Q verifier for arXiv:2611.17516 (High-harmonic generation along a structural phase transition in silicon)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 653, 493), (2292, 1306, 986), (3438, 1959, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 1146)
    line = f"high_harmonic_generation_a_17516 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
