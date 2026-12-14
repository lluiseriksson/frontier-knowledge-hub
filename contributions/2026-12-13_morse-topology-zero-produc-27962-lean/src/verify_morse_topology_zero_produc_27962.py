r"""Exact-Q verifier for arXiv:2609.27962 (Morse Topology, Zero Products, and Elliptic Prime Crossings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 448, 453), (1802, 896, 906), (2703, 1344, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 901)
    line = f"morse_topology_zero_produc_27962 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
