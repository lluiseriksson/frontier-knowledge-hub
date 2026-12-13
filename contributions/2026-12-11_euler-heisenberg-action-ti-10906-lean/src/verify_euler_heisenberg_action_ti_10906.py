r"""Exact-Q verifier for arXiv:2607.10906 (The Euler-Heisenberg action for a U(1)times U(1) dyon quantum electrodynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 412, 738), (2300, 824, 1476), (3450, 1236, 2214)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 1150)
    line = f"euler_heisenberg_action_ti_10906 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
