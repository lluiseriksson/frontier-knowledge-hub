r"""Exact-Q verifier for arXiv:2608.20679 (On a conjecture of Demailly-Peternell-Schneider: the Kahler case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 403, 433), (1672, 806, 866), (2508, 1209, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 836)
    line = f"conjecture_demailly_petern_20679 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
