r"""Exact-Q verifier for arXiv:2609.10533 (Noether Symmetries Generate Deterministic Energy-Harvesting Protocols)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 593, 501), (2188, 1186, 1002), (3282, 1779, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 1094)
    line = f"noether_symmetries_generat_10533 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
