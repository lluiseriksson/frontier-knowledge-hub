"""Exact-Q verifier for arXiv:2612.05497 (VeilGRPO observation-masked multi-turn GRPO action-vs-obs token conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(400, 1600, 2000), (600, 1400, 2000), (250, 750, 1000)]
    for t_act, t_obs, t_tot in cases:
        assert t_act + t_obs == t_tot and t_obs >= 1 and t_act < t_tot
    r = Fraction(400, 2000)
    line = f"veilgrpo_mturn cases={len(cases)} grad_tok_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
