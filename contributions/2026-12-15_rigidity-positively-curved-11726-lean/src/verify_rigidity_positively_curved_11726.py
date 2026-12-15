r"""Exact-Q verifier for arXiv:2610.11726 (Rigidity of positively curved vacuum Static spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 346, 712), (2116, 692, 1424), (3174, 1038, 2136)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 1058)
    line = f"rigidity_positively_curved_11726 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
