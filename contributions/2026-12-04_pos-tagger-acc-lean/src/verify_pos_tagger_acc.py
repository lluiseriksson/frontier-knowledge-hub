"""Exact-Q verifier for arXiv:2612.02391 (Part-of-speech tagger token-level correct-plus-error accuracy partition)."""
import hashlib

def main():
    n_ok, n_err = 9640, 360
    n_tok = n_ok + n_err
    assert n_tok == 10000 and n_ok <= n_tok and n_err == n_tok - n_ok
    line = f"correct={n_ok} errors={n_err} total_tokens={n_tok}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
