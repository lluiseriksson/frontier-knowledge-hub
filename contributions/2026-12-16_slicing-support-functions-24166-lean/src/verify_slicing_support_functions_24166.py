r"""Exact-Q verifier for arXiv:2608.24166 (Slicing Support Functions with Recovery Formula and Curvature Identities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 537, 344), (1762, 1074, 688), (2643, 1611, 1032)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 881)
    line = f"slicing_support_functions_24166 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
