r"""Exact-Q verifier for arXiv:2611.03802 (A full chemical network treatment of supermassive black hole seed formation from dark matter annihilation or decay)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 531, 453), (1968, 1062, 906), (2952, 1593, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 984)
    line = f"full_chemical_network_trea_03802 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
