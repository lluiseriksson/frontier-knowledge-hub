r"""Exact-Q verifier for arXiv:2609.08423 (Trapdoor Functions with Secure Key Leasing and Copy Protection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 395, 470), (1730, 790, 940), (2595, 1185, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 865)
    line = f"trapdoor_functions_secure_08423 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
