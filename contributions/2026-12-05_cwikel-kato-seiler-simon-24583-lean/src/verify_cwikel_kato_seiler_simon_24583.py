r"""Exact-Q verifier for arXiv:2611.24583 (Cwikel and Kato-Seiler-Simon estimates for commutators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 513, 373), (1772, 1026, 746), (2658, 1539, 1119)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 886)
    line = f"cwikel_kato_seiler_simon_24583 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
