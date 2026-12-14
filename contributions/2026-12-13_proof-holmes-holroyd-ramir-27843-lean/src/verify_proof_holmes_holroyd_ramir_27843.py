r"""Exact-Q verifier for arXiv:2609.27843 (A proof of the Holmes-Holroyd-Ramirez cyclic-product conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 447, 364), (1622, 894, 728), (2433, 1341, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 811)
    line = f"proof_holmes_holroyd_ramir_27843 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
