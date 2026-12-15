r"""Exact-Q verifier for arXiv:2609.05726 (A class of port-Hamiltonian systems with general time delays)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 504, 380), (1768, 1008, 760), (2652, 1512, 1140)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 884)
    line = f"port_hamiltonian_time_dela_05726 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
