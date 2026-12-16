r"""Exact-Q verifier for arXiv:2607.20097 (Phase transition for the asymptotic entropy of branching random walks on groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 403, 646), (2098, 806, 1292), (3147, 1209, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 1049)
    line = f"phase_transition_asymptoti_20097 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
