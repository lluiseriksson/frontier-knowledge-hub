"""Exact-Q verifier for arXiv:2612.01682 (Decoder-only transformer causal attention mask triangular count)."""
import hashlib

def main():
    L = 16
    n_causal = L * (L + 1) // 2
    assert 2 * n_causal == L * (L + 1) == 272 and n_causal == 136
    line = f"seq_len={L} causal_entries={n_causal} full_entries={L * L}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
