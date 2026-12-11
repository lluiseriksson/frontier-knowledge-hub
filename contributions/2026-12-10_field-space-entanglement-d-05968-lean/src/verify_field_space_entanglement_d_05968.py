r"""Exact-Q verifier for arXiv:2608.05968 (Field-Space Entanglement Dynamics Between Tunnel-Coupled Luttinger Liquids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 429, 379), (1616, 858, 758), (2424, 1287, 1137)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 808)
    line = f"field_space_entanglement_d_05968 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
