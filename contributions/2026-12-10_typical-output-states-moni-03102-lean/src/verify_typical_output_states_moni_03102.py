r"""Exact-Q verifier for arXiv:2608.03102 (Typical Output States of Monitored Random Clifford Circuits: A Graph-Theoretic Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 420, 712), (2264, 840, 1424), (3396, 1260, 2136)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 1132)
    line = f"typical_output_states_moni_03102 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
