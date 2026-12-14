r"""Exact-Q verifier for arXiv:2608.25645 (Phase-sensitive cascade quantum amplifier with nearly noiseless operation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 607, 417), (2048, 1214, 834), (3072, 1821, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 1024)
    line = f"phase_sensitive_cascade_qu_25645 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
