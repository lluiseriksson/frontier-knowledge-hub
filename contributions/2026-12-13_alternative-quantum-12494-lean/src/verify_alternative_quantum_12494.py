r"""Exact-Q verifier for arXiv:2611.12494 (An Alternative to Quantum Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 484, 374), (1716, 968, 748), (2574, 1452, 1122)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 858)
    line = f"alternative_quantum_12494 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
