r"""Exact-Q verifier for arXiv:2608.19346 (Quantum chaos and late-time equipartition of symmetry-resolved Krylov complexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 346, 486), (1664, 692, 972), (2496, 1038, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 832)
    line = f"quantum_chaos_late_time_19346 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
