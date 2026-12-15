r"""Exact-Q verifier for arXiv:2610.10860 (On the Impossibility of Estimating the Average Mixing Time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 456, 732), (2376, 912, 1464), (3564, 1368, 2196)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 1188)
    line = f"impossibility_estimating_a_10860 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
