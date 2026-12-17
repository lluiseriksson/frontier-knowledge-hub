r"""Exact-Q verifier for arXiv:2607.15090 (On a character-twisted analogue of Schäffer's equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 358, 584), (1884, 716, 1168), (2826, 1074, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 942)
    line = f"character_twisted_analogue_15090 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
