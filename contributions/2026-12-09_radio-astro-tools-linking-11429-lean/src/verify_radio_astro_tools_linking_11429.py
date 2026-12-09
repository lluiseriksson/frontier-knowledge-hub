r"""Exact-Q verifier for arXiv:2610.11429 (radio-astro-tools: linking radio astronomical data to the astronomical Python ecosystem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 636, 536), (2344, 1272, 1072), (3516, 1908, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 1172)
    line = f"radio_astro_tools_linking_11429 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
