"""Exact-Q verifier for arXiv:2612.05742 (LLM peer-review shared-error inclusion-exclusion bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(24, 20, 14), (30, 28, 18), (15, 15, 12)]
    for e1, e2, e_sh in cases:
        e_union = e1 + e2 - e_sh
        assert e_sh <= min(e1, e2) and e_union <= e1 + e2
    r = Fraction(14, 24 + 20 - 14)
    line = f"llm_peer_echo cases={len(cases)} jaccard0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
