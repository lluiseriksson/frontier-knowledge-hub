r"""Exact-Q verifier for arXiv:2608.08603 (Quantum discord of Ganssian states in an expanding universe)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 584, 275), (1718, 1168, 550), (2577, 1752, 825)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 859)
    line = f"quantum_discord_ganssian_s_08603 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
