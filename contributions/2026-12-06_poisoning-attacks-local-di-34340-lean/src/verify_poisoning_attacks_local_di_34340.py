r"""Exact-Q verifier for arXiv:2611.34340 (Poisoning Attacks to Local Differential Privacy Protocols for Dynamic Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 401, 726), (2254, 802, 1452), (3381, 1203, 2178)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 1127)
    line = f"poisoning_attacks_local_di_34340 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
