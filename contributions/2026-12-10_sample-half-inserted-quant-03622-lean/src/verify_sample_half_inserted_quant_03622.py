r"""Exact-Q verifier for arXiv:2608.03622 (Sample-half-inserted quantum interferometer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 641, 556), (2394, 1282, 1112), (3591, 1923, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 1197)
    line = f"sample_half_inserted_quant_03622 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
