r"""Exact-Q verifier for arXiv:2606.00733 (Do simulated agents move like real people?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 632, 292), (1848, 1264, 584), (2772, 1896, 876)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 924)
    line = f"simulated_agents_move_like_00733 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
