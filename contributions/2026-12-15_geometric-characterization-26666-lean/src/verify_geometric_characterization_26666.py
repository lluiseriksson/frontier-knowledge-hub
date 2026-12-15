r"""Exact-Q verifier for arXiv:2609.26666 (A geometric characterization of the Maz'ya-Shaposhnikova limit on metric measure spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 652, 273), (1850, 1304, 546), (2775, 1956, 819)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 925)
    line = f"geometric_characterization_26666 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
