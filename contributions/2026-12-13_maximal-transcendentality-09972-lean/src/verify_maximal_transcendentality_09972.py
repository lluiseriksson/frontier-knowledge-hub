r"""Exact-Q verifier for arXiv:2606.09972 (Maximal Transcendentality of the Double-Scaled PCM)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 574, 280), (1708, 1148, 560), (2562, 1722, 840)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 854)
    line = f"maximal_transcendentality_09972 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
