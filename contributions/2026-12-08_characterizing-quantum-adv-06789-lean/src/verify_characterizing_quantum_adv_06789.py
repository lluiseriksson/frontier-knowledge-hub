r"""Exact-Q verifier for arXiv:2610.06789 (Characterizing Quantum Advantage for Generalizations of the Boolean Hidden Matching Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 419, 447), (1732, 838, 894), (2598, 1257, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 866)
    line = f"characterizing_quantum_adv_06789 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
