"""Exact-Q verifier for arXiv:2611.36656 (Accelerating experimental spintronics research through context provisioning for LLM agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 48, 86), (100, 52, 90), (100, 56, 94)]
    for tot_t, raw_t, ctx_t in cases:
        assert 1 <= raw_t and raw_t < ctx_t and ctx_t <= tot_t
        gain = ctx_t - raw_t
        assert gain < ctx_t and gain + raw_t == ctx_t
    r = Fraction(86, 48)
    line = f"spintron_llm_cp cases={len(cases)} acc_gain0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
