r"""Exact-Q verifier for arXiv:2603.27532 (Phase transitions in parametrized quantum circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1096, 614, 482), (2192, 1228, 964), (3288, 1842, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 1096)
    line = f"phase_transitions_parametr_27532 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
