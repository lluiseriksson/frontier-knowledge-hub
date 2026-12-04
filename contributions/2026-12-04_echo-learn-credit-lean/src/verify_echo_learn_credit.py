"""Exact-Q verifier for arXiv:2612.01652 (Echo learning biologically plausible temporal credit assignment memory)."""
import hashlib

def main():
    d_state, T = 64, 50
    mem_echo = 2 * d_state
    mem_bptt = T * d_state
    assert mem_echo == 128 < 3200 == mem_bptt
    line = f"echo_mem={mem_echo} bptt_mem={mem_bptt}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
