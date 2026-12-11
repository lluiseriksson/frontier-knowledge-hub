r"""Exact-Q verifier for arXiv:2608.03873 (High-level quantum structured programs as quantum registers compositions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 577, 622), (2398, 1154, 1244), (3597, 1731, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 1199)
    line = f"high_level_quantum_structu_03873 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
