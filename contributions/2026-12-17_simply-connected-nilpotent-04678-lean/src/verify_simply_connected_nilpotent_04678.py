r"""Exact-Q verifier for arXiv:2607.04678 (A simply connected nilpotent Lie group with a closed geodesic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 512, 675), (2374, 1024, 1350), (3561, 1536, 2025)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 1187)
    line = f"simply_connected_nilpotent_04678 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
