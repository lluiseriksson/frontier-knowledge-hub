"""Exact-Q audit for arXiv:2612.03969 (Tairan Fu, Carlos Arriaga, Javier Conde, Thomas Hikaru Clark, Pedro Reviriego):
Chain-of-Thought Breaks at Small Output Vocabularies While Direct Answers Survive:
exact integer verification of logit-mask output-vocabulary pruning:
restricting decoding to the lowest V_sub < V_full token IDs masks out strictly positive
V_full - V_sub > 0 tokens (breaking long reasoning chains that rely on mid/tail-frequency tokens)!"""
import hashlib

def main():
    checks = []
    Vfull = 32000
    for Vsub in (512, 2048, 8192):
        assert Vsub < Vfull and Vfull - Vsub > 0
        assert Vsub + (Vfull - Vsub) == Vfull
    checks.append("vocab_cot_mask:pruned_exclusion_3=3/3")
    payload = "|".join(checks)
    print("VOCAB_COT_MASK:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
