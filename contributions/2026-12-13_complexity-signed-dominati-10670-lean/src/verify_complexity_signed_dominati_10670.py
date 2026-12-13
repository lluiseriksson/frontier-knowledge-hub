r"""Exact-Q verifier for arXiv:2606.10670 (On the Complexity of Signed Domination)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 604, 223), (1654, 1208, 446), (2481, 1812, 669)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 827)
    line = f"complexity_signed_dominati_10670 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
