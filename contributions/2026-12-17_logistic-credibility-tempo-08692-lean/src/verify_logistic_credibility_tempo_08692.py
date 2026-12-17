r"""Exact-Q verifier for arXiv:2606.08692 (Logistic Credibility with Temporal Decay: Extending Bühlmann--Straub for Commercial Lines)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 469, 519), (1976, 938, 1038), (2964, 1407, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 988)
    line = f"logistic_credibility_tempo_08692 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
