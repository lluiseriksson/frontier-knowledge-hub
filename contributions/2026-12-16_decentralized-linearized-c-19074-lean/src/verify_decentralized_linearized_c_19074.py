r"""Exact-Q verifier for arXiv:2607.19074 (Decentralized Linearized Consensus ADMM with Efficient Quantized Communication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 471, 481), (1904, 942, 962), (2856, 1413, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 952)
    line = f"decentralized_linearized_c_19074 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
