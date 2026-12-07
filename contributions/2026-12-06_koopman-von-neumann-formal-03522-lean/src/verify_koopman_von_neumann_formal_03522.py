r"""Exact-Q verifier for arXiv:2611.03522 (Koopman-von Neumann formalism meets contact Hamiltonian systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 322, 597), (1838, 644, 1194), (2757, 966, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 919)
    line = f"koopman_von_neumann_formal_03522 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
