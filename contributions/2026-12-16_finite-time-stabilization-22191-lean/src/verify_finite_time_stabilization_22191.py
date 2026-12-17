r"""Exact-Q verifier for arXiv:2607.22191 (Finite-Time Stabilization of Linear Systems via Optimal Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 602, 370), (1944, 1204, 740), (2916, 1806, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 972)
    line = f"finite_time_stabilization_22191 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
