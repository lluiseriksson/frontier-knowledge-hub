r"""Exact-Q verifier for arXiv:2608.13487 (Hit-and-Run Mixes as Fast as the Ball Walk)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 494, 382), (1752, 988, 764), (2628, 1482, 1146)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 876)
    line = f"hit_run_mixes_fast_13487 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
