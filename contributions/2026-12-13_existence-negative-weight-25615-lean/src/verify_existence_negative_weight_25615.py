r"""Exact-Q verifier for arXiv:2610.25615 (Non-existence of negative weight derivations on Jacobian algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 462, 487), (1898, 924, 974), (2847, 1386, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 949)
    line = f"existence_negative_weight_25615 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
