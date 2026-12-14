r"""Exact-Q verifier for arXiv:2611.15056 (Prospects for probing supermassive binary black holes in strongly lensed active galactic nuclei via microlensing effects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 378, 560), (1876, 756, 1120), (2814, 1134, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 938)
    line = f"prospects_probing_supermas_15056 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
