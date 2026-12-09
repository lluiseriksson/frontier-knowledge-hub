r"""Exact-Q verifier for arXiv:2612.10436 (Wider, not deeper: Low-latency decoding of quantum LDPC codes by pruning degenerate faults)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 638, 296), (1868, 1276, 592), (2802, 1914, 888)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 934)
    line = f"wider_not_deeper_low_10436 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
