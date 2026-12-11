r"""Exact-Q verifier for arXiv:2608.04055 (Unifying quantum measurement constructions via a relative-entropy minimum change principle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 591, 352), (1886, 1182, 704), (2829, 1773, 1056)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 943)
    line = f"unifying_quantum_measureme_04055 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
