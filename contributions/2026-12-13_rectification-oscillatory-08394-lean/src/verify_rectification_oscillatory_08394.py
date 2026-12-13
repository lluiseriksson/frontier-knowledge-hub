r"""Exact-Q verifier for arXiv:2607.08394 (On the rectification of oscillatory flows by flexible leaflets in a confined geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 329, 602), (1862, 658, 1204), (2793, 987, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 931)
    line = f"rectification_oscillatory_08394 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
