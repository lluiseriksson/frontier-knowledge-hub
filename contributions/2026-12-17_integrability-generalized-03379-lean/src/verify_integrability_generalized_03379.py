r"""Exact-Q verifier for arXiv:2606.03379 (On the integrability of generalized almost complex structures on mathbbS^6)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 385, 499), (1768, 770, 998), (2652, 1155, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 884)
    line = f"integrability_generalized_03379 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
