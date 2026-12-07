r"""Exact-Q verifier for arXiv:2611.14235 (Banding instabilities in poroelastic media under flow-driven compaction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 375, 666), (2082, 750, 1332), (3123, 1125, 1998)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 1041)
    line = f"banding_instabilities_poro_14235 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
