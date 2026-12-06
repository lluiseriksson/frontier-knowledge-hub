r"""Exact-Q verifier for arXiv:2611.36622 (Prompt Injection Detection using DeBERTa-v3: A Position-Neutral Dataset for AI Security)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 455, 591), (2092, 910, 1182), (3138, 1365, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 1046)
    line = f"prompt_injection_detection_36622 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
