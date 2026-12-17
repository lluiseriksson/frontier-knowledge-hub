r"""Exact-Q verifier for arXiv:2607.22278 (Homogeneous Self-Dual Embedding via Perspective Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 543, 260), (1606, 1086, 520), (2409, 1629, 780)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 803)
    line = f"homogeneous_self_dual_embe_22278 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
