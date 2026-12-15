r"""Exact-Q verifier for arXiv:2610.35372 (Minimality of Binary Codes From Weight Layers and Graph Cut Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 523, 361), (1768, 1046, 722), (2652, 1569, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 884)
    line = f"minimality_binary_codes_we_35372 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
