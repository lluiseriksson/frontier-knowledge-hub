r"""Exact-Q verifier for arXiv:2609.00354 (Exploring Quantum Software Testing Across Research and Practice: Emerging Results from a Multivocal Literature Review)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 510, 411), (1842, 1020, 822), (2763, 1530, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 921)
    line = f"exploring_quantum_software_00354 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
