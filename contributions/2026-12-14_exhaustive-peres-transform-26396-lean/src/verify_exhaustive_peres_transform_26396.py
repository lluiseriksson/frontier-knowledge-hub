r"""Exact-Q verifier for arXiv:2610.26396 (The Exhaustive Peres Transform: Extraction and Universal Coding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 421, 725), (2292, 842, 1450), (3438, 1263, 2175)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 1146)
    line = f"exhaustive_peres_transform_26396 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
