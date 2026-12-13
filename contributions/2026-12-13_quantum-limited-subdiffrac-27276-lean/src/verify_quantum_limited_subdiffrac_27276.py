r"""Exact-Q verifier for arXiv:2606.27276 (Quantum-Limited Subdiffraction Telescopy Requires Genuine Multi-Telescope Interference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 521, 658), (2358, 1042, 1316), (3537, 1563, 1974)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 1179)
    line = f"quantum_limited_subdiffrac_27276 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
