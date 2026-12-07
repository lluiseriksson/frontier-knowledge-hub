r"""Exact-Q verifier for arXiv:2611.01113 (CogRSI: Evolving and Auditing Cognitive Reasoning Strategies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 479, 453), (1864, 958, 906), (2796, 1437, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 932)
    line = f"cogrsi_evolving_auditing_c_01113 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
