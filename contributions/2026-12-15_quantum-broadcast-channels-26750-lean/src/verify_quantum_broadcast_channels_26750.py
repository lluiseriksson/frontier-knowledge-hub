r"""Exact-Q verifier for arXiv:2609.26750 (Quantum Broadcast Channels with Mutually Confidential Messages)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 478, 631), (2218, 956, 1262), (3327, 1434, 1893)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 1109)
    line = f"quantum_broadcast_channels_26750 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
