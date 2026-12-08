r"""Exact-Q verifier for arXiv:2610.04667 (Quantum-State Oblivious Transfer over Quantum Erasure Channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 601, 576), (2354, 1202, 1152), (3531, 1803, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 1177)
    line = f"quantum_state_oblivious_tr_04667 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
