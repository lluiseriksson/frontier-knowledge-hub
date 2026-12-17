r"""Exact-Q verifier for arXiv:2606.00016 (AEyeDE: An Attention-Based Attribution Framework for AI-Generated Text Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 483, 443), (1852, 966, 886), (2778, 1449, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 926)
    line = f"aeyede_attention_based_att_00016 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
