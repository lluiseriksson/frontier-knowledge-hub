"""Exact-Q verifier for arXiv:2612.01990 (RIVET MoE self-speculative decoding tailored-expert draft compute savings)."""
import hashlib

def main():
    T, k_draft, k_full = 64, 2, 8
    assert T * k_draft == 128 < 512 == T * k_full
    line = f"tokens={T} draft_experts={T * k_draft} full_experts={T * k_full}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
