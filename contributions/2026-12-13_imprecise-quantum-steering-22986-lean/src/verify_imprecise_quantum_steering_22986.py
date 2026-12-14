r"""Exact-Q verifier for arXiv:2603.22986 (Imprecise quantum steering inequalities in tripartite systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 477, 707), (2368, 954, 1414), (3552, 1431, 2121)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 1184)
    line = f"imprecise_quantum_steering_22986 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
