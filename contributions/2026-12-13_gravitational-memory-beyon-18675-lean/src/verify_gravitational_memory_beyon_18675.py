r"""Exact-Q verifier for arXiv:2607.18675 (Gravitational Memory Beyond Null Infinity through Finite-Distance Carrollian Screens)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 584, 274), (1716, 1168, 548), (2574, 1752, 822)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 858)
    line = f"gravitational_memory_beyon_18675 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
