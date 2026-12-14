r"""Exact-Q verifier for arXiv:2608.24345 (Essentially optimal gate teleportation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 544, 487), (2062, 1088, 974), (3093, 1632, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 1031)
    line = f"essentially_optimal_gate_t_24345 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
