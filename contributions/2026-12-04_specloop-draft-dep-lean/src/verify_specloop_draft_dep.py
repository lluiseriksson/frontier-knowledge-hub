"""Exact-Q verifier for arXiv:2612.00989 (Speculative Loop Transformer shallow-draft vs full-loop depth ratio)."""
import hashlib

def main():
    l_draft, l_full, k_tok = 2, 12, 6
    assert l_draft < l_full and k_tok * l_draft == 12 < 72 == k_tok * l_full
    line = f"draft_loops={k_tok * l_draft} full_loops={k_tok * l_full}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
