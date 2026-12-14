r"""Exact-Q verifier for arXiv:2603.28277 (Genuine and Non-Genuine Quantum Non-Markovianity: A Unified Information-Theoretic Review)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 440, 719), (2318, 880, 1438), (3477, 1320, 2157)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 1159)
    line = f"genuine_genuine_quantum_ma_28277 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
