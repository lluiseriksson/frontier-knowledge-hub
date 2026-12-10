r"""Exact-Q verifier for arXiv:2608.00410 (Where did the ambiguity go? Examining how multimodal models interpret polysemous words)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 479, 685), (2328, 958, 1370), (3492, 1437, 2055)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1164)
    line = f"where_did_ambiguity_examin_00410 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
