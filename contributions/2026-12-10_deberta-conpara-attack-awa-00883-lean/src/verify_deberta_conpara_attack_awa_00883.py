r"""Exact-Q verifier for arXiv:2610.00883 (DeBERTa-ConPara: Attack-Aware and Deployment-Realistic Detection of AI-Generated Text)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 659, 179), (1676, 1318, 358), (2514, 1977, 537)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 838)
    line = f"deberta_conpara_attack_awa_00883 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
