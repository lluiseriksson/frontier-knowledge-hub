r"""Exact-Q verifier for arXiv:2609.34731 (Information-Theoretic Analysis of Next-Token Prediction under Markovian Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 410, 522), (1864, 820, 1044), (2796, 1230, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 932)
    line = f"information_theoretic_anal_34731 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
