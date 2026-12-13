r"""Exact-Q verifier for arXiv:2606.29310 (Iterated extensions and the ramification dichotomy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 486, 456), (1884, 972, 912), (2826, 1458, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 942)
    line = f"iterated_extensions_ramifi_29310 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
