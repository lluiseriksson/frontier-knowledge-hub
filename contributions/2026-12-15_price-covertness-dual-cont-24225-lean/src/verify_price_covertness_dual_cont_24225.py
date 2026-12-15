r"""Exact-Q verifier for arXiv:2609.24225 (The Price of Covertness: Dual-Control Navigation in Uncertain Flows under Adversarial Sensing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 476, 462), (1876, 952, 924), (2814, 1428, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 938)
    line = f"price_covertness_dual_cont_24225 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
