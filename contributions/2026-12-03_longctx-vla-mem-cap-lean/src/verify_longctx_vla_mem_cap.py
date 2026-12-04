"""Exact-Q verifier for arXiv:2612.03534 (LongContextVLA compressed visual-token memory budget)."""
import hashlib

def main():
    frames, raw_tok, comp_tok = 200, 256, 16
    raw_mem, comp_mem = frames * raw_tok, frames * comp_tok
    assert comp_mem == 3200 <= 51200 == raw_mem
    assert raw_mem - comp_mem == frames * (raw_tok - comp_tok)
    line = f"frames={frames} raw_mem={raw_mem} comp_mem={comp_mem}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
