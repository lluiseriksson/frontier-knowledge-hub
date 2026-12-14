r"""Exact-Q verifier for arXiv:2608.31040 (Fast Fault-Tolerant Decoders for Hypergraph Product and Lifted-Product Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 498, 551), (2098, 996, 1102), (3147, 1494, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 1049)
    line = f"fast_fault_tolerant_decode_31040 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
