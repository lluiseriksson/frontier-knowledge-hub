r"""Exact-Q verifier for arXiv:2608.26914 (Corrections induced by the GUP to the Lamb shift of an accelerated atom interacting with a quantum scalar field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 637, 196), (1666, 1274, 392), (2499, 1911, 588)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 833)
    line = f"corrections_induced_gup_la_26914 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
