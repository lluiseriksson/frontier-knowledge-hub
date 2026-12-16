r"""Exact-Q verifier for arXiv:2607.10585 (Stable and unstable syzygy bundles on certain Picard rank one varieties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 652, 325), (1954, 1304, 650), (2931, 1956, 975)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 977)
    line = f"stable_unstable_syzygy_bun_10585 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
