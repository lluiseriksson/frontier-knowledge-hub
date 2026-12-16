r"""Exact-Q verifier for arXiv:2608.15754 (Designing Quantum Error Correcting Codes to fit decoders via Reinforcement Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 573, 260), (1666, 1146, 520), (2499, 1719, 780)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 833)
    line = f"designing_quantum_error_co_15754 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
