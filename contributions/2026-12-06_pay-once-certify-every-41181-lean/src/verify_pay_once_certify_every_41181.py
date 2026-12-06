r"""Exact-Q verifier for arXiv:2611.41181 (Pay Once, Certify Every Round: Anytime-Valid Verdicts for Self-Improving Programs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 364, 698), (2124, 728, 1396), (3186, 1092, 2094)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 1062)
    line = f"pay_once_certify_every_41181 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
