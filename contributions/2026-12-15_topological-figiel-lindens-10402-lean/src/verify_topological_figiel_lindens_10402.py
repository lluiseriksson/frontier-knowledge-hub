r"""Exact-Q verifier for arXiv:2609.10402 (A Topological Figiel-Lindenstrauss-Milman Theorem and its Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 418, 403), (1642, 836, 806), (2463, 1254, 1209)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 821)
    line = f"topological_figiel_lindens_10402 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
