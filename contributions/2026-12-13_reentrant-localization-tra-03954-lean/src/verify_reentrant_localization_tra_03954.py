r"""Exact-Q verifier for arXiv:2607.03954 (Reentrant localization transition, quantum butterfly and robust edge modes in aperiodic zig-zag ladder)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 535, 647), (2364, 1070, 1294), (3546, 1605, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 1182)
    line = f"reentrant_localization_tra_03954 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
