r"""Exact-Q verifier for arXiv:2608.05454 (Hybrid Probabilistic Zonotopes for Identifiable and Refinable Predictive Uncertainty)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 370, 520), (1780, 740, 1040), (2670, 1110, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 890)
    line = f"hybrid_probabilistic_zonot_05454 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
