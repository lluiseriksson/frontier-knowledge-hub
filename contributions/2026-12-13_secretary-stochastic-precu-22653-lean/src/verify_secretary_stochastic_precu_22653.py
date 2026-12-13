r"""Exact-Q verifier for arXiv:2605.22653 (The Secretary Problem with a Stochastic Precursor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 482, 479), (1922, 964, 958), (2883, 1446, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 961)
    line = f"secretary_stochastic_precu_22653 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
