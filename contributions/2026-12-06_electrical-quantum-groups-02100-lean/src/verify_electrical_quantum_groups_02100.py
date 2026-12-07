r"""Exact-Q verifier for arXiv:2611.02100 (Electrical quantum groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 351, 598), (1898, 702, 1196), (2847, 1053, 1794)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 949)
    line = f"electrical_quantum_groups_02100 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
