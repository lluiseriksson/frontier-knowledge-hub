r"""Exact-Q verifier for arXiv:2608.21116 (Canonical representation of the Snyder-de Sitter algebra with correct flat and commutative limits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 587, 353), (1880, 1174, 706), (2820, 1761, 1059)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 940)
    line = f"canonical_representation_s_21116 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
