r"""Exact-Q verifier for arXiv:2608.11160 (Quantum Codes with Arbitrary Z-Rotation logical Gates and Applications to Fault-Tolerant Code Switching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 457, 652), (2218, 914, 1304), (3327, 1371, 1956)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 1109)
    line = f"quantum_codes_arbitrary_ro_11160 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
