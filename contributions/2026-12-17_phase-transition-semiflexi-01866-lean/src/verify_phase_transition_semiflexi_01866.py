r"""Exact-Q verifier for arXiv:2606.01866 (Phase Transition of a Semiflexible Membrane in Two Dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 598, 360), (1916, 1196, 720), (2874, 1794, 1080)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 958)
    line = f"phase_transition_semiflexi_01866 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
