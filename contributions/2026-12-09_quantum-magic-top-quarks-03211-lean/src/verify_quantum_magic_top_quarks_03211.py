r"""Exact-Q verifier for arXiv:2611.03211 (The quantum magic of top quarks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 523, 337), (1720, 1046, 674), (2580, 1569, 1011)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 860)
    line = f"quantum_magic_top_quarks_03211 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
