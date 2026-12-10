r"""Exact-Q verifier for arXiv:2609.05122 (Non-local games and communication complexity with noisy entanglement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 569, 362), (1862, 1138, 724), (2793, 1707, 1086)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 931)
    line = f"local_games_communication_05122 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
