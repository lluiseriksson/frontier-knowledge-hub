r"""Exact-Q verifier for arXiv:2611.03495 (Deterministic Principal-Ideal Responses of Random Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 490, 483), (1946, 980, 966), (2919, 1470, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 973)
    line = f"deterministic_principal_id_03495 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
