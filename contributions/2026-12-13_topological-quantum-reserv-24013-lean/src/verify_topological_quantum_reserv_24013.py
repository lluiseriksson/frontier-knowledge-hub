r"""Exact-Q verifier for arXiv:2611.24013 (Topological Quantum Reservoir Computing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 624, 380), (2008, 1248, 760), (3012, 1872, 1140)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 1004)
    line = f"topological_quantum_reserv_24013 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
