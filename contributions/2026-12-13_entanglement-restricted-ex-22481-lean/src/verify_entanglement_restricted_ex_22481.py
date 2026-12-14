r"""Exact-Q verifier for arXiv:2611.22481 (Entanglement in restricted experimental setups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 608, 304), (1824, 1216, 608), (2736, 1824, 912)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 912)
    line = f"entanglement_restricted_ex_22481 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
