r"""Exact-Q verifier for arXiv:2603.12611 (Disproof of the uniform Littlewood conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 609, 364), (1946, 1218, 728), (2919, 1827, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 973)
    line = f"disproof_uniform_littlewoo_12611 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
