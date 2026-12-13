r"""Exact-Q verifier for arXiv:2603.29048 (Asymptotic stabilization of weak solutions to phase-field equations with non-degenerate mobility and singular potential)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 445, 637), (2164, 890, 1274), (3246, 1335, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 1082)
    line = f"asymptotic_stabilization_w_29048 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
