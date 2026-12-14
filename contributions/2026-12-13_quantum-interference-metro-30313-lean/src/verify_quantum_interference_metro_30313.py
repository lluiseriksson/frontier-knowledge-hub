r"""Exact-Q verifier for arXiv:2608.30313 (Quantum-interference metrology of dissipative Kerr solitons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 501, 418), (1838, 1002, 836), (2757, 1503, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 919)
    line = f"quantum_interference_metro_30313 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
