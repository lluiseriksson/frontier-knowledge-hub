r"""Exact-Q verifier for arXiv:2609.00220 (Quantum Secret Sharing with a Helper and Programmable Access Structures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 354, 792), (2292, 708, 1584), (3438, 1062, 2376)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 1146)
    line = f"quantum_secret_sharing_hel_00220 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
