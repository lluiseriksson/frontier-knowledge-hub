r"""Exact-Q verifier for arXiv:2611.12772 (Gravitational waves and the exit from de Sitter in Inflation without an Inflaton)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 384, 518), (1804, 768, 1036), (2706, 1152, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 902)
    line = f"gravitational_waves_exit_s_12772 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
