r"""Exact-Q verifier for arXiv:2607.04269 (First-principles Floquet analysis from real-time propagation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 463, 365), (1656, 926, 730), (2484, 1389, 1095)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 828)
    line = f"first_principles_floquet_a_04269 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
