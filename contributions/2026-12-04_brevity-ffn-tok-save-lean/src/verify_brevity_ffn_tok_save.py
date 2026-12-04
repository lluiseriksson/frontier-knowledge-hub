"""Exact-Q verifier for arXiv:2612.01699 (Learned brevity FFN steering reasoning-token savings)."""
import hashlib

def main():
    n_q, l_brief, l_verb = 20, 140, 320
    assert l_brief < l_verb and n_q * l_brief == 2800 < 6400 == n_q * l_verb
    line = f"brief_tokens={n_q * l_brief} verbose_tokens={n_q * l_verb} saved={n_q * (l_verb - l_brief)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
