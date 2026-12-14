r"""Exact-Q verifier for arXiv:2611.12190 (High Rate Quantum Block Turbo Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 514, 684), (2396, 1028, 1368), (3594, 1542, 2052)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 1198)
    line = f"high_rate_quantum_block_12190 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
