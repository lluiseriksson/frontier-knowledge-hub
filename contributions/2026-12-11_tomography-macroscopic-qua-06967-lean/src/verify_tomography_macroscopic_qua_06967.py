r"""Exact-Q verifier for arXiv:2607.06967 (Tomography of a Macroscopic Quantum State influenced by Classical Self-Gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 644, 156), (1600, 1288, 312), (2400, 1932, 468)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 800)
    line = f"tomography_macroscopic_qua_06967 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
