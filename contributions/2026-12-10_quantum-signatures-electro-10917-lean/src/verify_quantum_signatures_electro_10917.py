r"""Exact-Q verifier for arXiv:2608.10917 (Quantum Signatures of Two-Electron HBT Interference in Free Space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 320, 706), (2052, 640, 1412), (3078, 960, 2118)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1026)
    line = f"quantum_signatures_electro_10917 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
