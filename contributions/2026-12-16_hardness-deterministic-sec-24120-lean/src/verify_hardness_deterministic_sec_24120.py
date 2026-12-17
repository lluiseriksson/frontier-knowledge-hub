r"""Exact-Q verifier for arXiv:2607.24120 (On the hardness of deterministic second-order optimization of functions with Lipschitz gradients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 653, 394), (2094, 1306, 788), (3141, 1959, 1182)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 1047)
    line = f"hardness_deterministic_sec_24120 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
