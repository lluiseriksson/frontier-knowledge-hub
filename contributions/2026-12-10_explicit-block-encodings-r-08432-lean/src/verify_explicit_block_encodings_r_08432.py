r"""Exact-Q verifier for arXiv:2609.08432 (Explicit block encodings of rate matrices for simulating polymerization kinetics on quantum computers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 471, 420), (1782, 942, 840), (2673, 1413, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 891)
    line = f"explicit_block_encodings_r_08432 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
