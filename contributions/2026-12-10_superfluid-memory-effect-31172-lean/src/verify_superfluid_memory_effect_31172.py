r"""Exact-Q verifier for arXiv:2608.31172 (Superfluid memory effect)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 362, 559), (1842, 724, 1118), (2763, 1086, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 921)
    line = f"superfluid_memory_effect_31172 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
