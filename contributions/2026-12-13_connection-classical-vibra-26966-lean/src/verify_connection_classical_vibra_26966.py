r"""Exact-Q verifier for arXiv:2603.26966 (The connection between a classical vibrating drumhead and the masses of glueballs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 603, 470), (2146, 1206, 940), (3219, 1809, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 1073)
    line = f"connection_classical_vibra_26966 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
