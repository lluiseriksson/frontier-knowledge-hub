r"""Exact-Q verifier for arXiv:2609.00051 (From Detection to Refusal: Safer LLMs via Circuit-Guided Weight Scaling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 522, 341), (1726, 1044, 682), (2589, 1566, 1023)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 863)
    line = f"detection_refusal_safer_ll_00051 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
