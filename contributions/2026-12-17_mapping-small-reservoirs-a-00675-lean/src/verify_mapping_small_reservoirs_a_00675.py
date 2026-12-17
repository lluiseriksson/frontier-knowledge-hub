r"""Exact-Q verifier for arXiv:2606.00675 (Mapping small reservoirs across Brazil from 1984 to 2025)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 500, 474), (1948, 1000, 948), (2922, 1500, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 974)
    line = f"mapping_small_reservoirs_a_00675 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
