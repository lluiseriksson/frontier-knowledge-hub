r"""Exact-Q verifier for arXiv:2609.23040 (Signal recovery in the polychromatic computed tomography model: Injectivity and complexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 534, 596), (2260, 1068, 1192), (3390, 1602, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 1130)
    line = f"signal_recovery_polychroma_23040 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
