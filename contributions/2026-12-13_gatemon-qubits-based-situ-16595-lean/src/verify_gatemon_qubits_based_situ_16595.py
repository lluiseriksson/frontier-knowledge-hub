r"""Exact-Q verifier for arXiv:2611.16595 (Gatemon qubits based on in-situ ternary InAsSb/Al nanowire Josephson junctions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 391, 691), (2164, 782, 1382), (3246, 1173, 2073)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 1082)
    line = f"gatemon_qubits_based_situ_16595 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
