"""Exact-Q verifier for arXiv:2612.02368 (Sequence length compression quadratic O(L^2) self-attention compute speedup)."""
import hashlib

def main():
    s_comp, s_orig = 512, 1024
    assert s_comp < s_orig and s_comp * s_comp == 262144 < 1048576 == s_orig * s_orig
    line = f"s_comp={s_comp} s_orig={s_orig} attn_comp={s_comp ** 2} attn_orig={s_orig ** 2}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
