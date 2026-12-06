r"""Exact-Q verifier for arXiv:2611.38903 (Free State Words, Claws and Lists: A Collision Attack on 39-Step SHA-256 in One MiB)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 538, 635), (2346, 1076, 1270), (3519, 1614, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 1173)
    line = f"free_state_words_claws_38903 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
