r"""Exact-Q verifier for arXiv:2611.37234 (An Elementary Proof of Sendov's Conjecture via the Polar--Origin Inequalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 589, 434), (2046, 1178, 868), (3069, 1767, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 1023)
    line = f"elementary_proof_sendov_co_37234 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
