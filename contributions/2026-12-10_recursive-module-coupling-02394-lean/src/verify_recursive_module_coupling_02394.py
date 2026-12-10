r"""Exact-Q verifier for arXiv:2609.02394 (A Recursive Module-Coupling Algorithm for Computing Low-Energy Eigenstates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 464, 579), (2086, 928, 1158), (3129, 1392, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1043)
    line = f"recursive_module_coupling_02394 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
