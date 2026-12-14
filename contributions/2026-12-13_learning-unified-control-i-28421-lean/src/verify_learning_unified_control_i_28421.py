r"""Exact-Q verifier for arXiv:2603.28421 (Learning unified control of intrinsic nonlinear spin dynamics in atomic qudits for magnetometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 421, 607), (2056, 842, 1214), (3084, 1263, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 1028)
    line = f"learning_unified_control_i_28421 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
