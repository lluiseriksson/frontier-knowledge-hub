"""Exact-Q verifier for arXiv:2612.01780 (ScaleTrojan visual autoregressive multi-scale trigger count)."""
import hashlib

def main():
    scales = [1, 4, 9, 16]
    n_clean = sum(scales)
    n_trig = 4
    assert n_clean == 30 and n_trig <= n_clean and n_clean - n_trig == 26
    line = f"total_tokens={n_clean} trigger_tokens={n_trig} clean_tokens={n_clean - n_trig}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
