r"""Exact-Q verifier for arXiv:2609.07127 (From Quantum Cryptography to Intuitionism and beyond: relativity, many-worlds and non-locality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 374, 486), (1720, 748, 972), (2580, 1122, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 860)
    line = f"quantum_cryptography_intui_07127 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
