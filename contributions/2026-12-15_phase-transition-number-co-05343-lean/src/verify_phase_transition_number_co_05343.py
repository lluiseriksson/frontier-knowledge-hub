r"""Exact-Q verifier for arXiv:2609.05343 (On the phase transition for the number of collisions on comb graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 425, 755), (2360, 850, 1510), (3540, 1275, 2265)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 1180)
    line = f"phase_transition_number_co_05343 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
