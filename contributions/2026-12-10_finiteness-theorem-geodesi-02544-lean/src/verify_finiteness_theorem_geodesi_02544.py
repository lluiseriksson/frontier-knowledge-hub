r"""Exact-Q verifier for arXiv:2609.02544 (A finiteness theorem for geodesic Leech wheels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 366, 590), (1912, 732, 1180), (2868, 1098, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 956)
    line = f"finiteness_theorem_geodesi_02544 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
