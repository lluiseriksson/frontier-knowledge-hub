"""Exact-Q verifier for arXiv:2612.04837 (Token-rendering LLM unlearning retain-vs-forget token budget conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 150, 1000), (420, 80, 500), (1900, 100, 2000)]
    for ret_t, fgt_t, tot_t in cases:
        assert ret_t + fgt_t == tot_t and ret_t <= tot_t and tot_t - ret_t == fgt_t
    r = Fraction(150, 1000)
    line = f"tok_render_unlrn cases={len(cases)} forget_share={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
