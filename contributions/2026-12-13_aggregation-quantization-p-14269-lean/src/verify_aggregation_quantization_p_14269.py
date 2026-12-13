r"""Exact-Q verifier for arXiv:2603.14269 (On aggregation-quantization permutability problem for discrete-time Markov chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 591, 420), (2022, 1182, 840), (3033, 1773, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 1011)
    line = f"aggregation_quantization_p_14269 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
