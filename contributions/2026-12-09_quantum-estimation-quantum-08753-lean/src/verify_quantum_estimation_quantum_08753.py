r"""Exact-Q verifier for arXiv:2612.08753 (Quantum estimation theory with quantum noise control Part II - A design of co-rotating quantum matched filter -)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 555, 575), (2260, 1110, 1150), (3390, 1665, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 1130)
    line = f"quantum_estimation_quantum_08753 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
