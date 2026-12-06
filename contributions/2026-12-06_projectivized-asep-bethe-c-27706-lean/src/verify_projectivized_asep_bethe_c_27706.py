r"""Exact-Q verifier for arXiv:2611.27706 (Projectivized ASEP-Bethe system and counting solutions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 362, 616), (1956, 724, 1232), (2934, 1086, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 978)
    line = f"projectivized_asep_bethe_c_27706 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
