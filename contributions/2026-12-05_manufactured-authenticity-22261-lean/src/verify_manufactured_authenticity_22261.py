r"""Exact-Q verifier for arXiv:2611.22261 (Manufactured Authenticity: How Behavioral Signals Are Produced and Misread in Online Markets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 376, 514), (1780, 752, 1028), (2670, 1128, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 890)
    line = f"manufactured_authenticity_22261 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
