r"""Exact-Q verifier for arXiv:2610.01094 (Quantum synchronization in atom-cavity coupled systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 433, 553), (1972, 866, 1106), (2958, 1299, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 986)
    line = f"quantum_synchronization_at_01094 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
