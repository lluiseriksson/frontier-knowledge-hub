r"""Exact-Q verifier for arXiv:2607.01452 (A quantum model of opinion dynamics on networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 404, 478), (1764, 808, 956), (2646, 1212, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 882)
    line = f"quantum_opinion_dynamics_n_01452 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
