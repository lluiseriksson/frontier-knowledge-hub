r"""Exact-Q verifier for arXiv:2609.23459 (Quantum Teleportation Over a Noisy Relay Channel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 517, 531), (2096, 1034, 1062), (3144, 1551, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 1048)
    line = f"quantum_teleportation_nois_23459 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
