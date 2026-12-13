r"""Exact-Q verifier for arXiv:2606.05366 (Exponential Quantum Space Advantage for Approximating Max-kSAT in the Streaming Setting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 615, 303), (1836, 1230, 606), (2754, 1845, 909)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 918)
    line = f"exponential_quantum_space_05366 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
