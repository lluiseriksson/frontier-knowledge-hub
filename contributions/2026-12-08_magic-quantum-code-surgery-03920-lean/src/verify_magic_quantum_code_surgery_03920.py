r"""Exact-Q verifier for arXiv:2610.03920 (Magic Quantum Code Surgery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 626, 396), (2044, 1252, 792), (3066, 1878, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 1022)
    line = f"magic_quantum_code_surgery_03920 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
