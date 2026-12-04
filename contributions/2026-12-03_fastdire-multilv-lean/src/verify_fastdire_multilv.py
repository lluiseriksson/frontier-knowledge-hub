"""Exact-Q verifier for arXiv:2612.03220 (FastDIRE few-step vs full-DDIM reconstruction detection speedup)."""
import hashlib

def main():
    images, s_full, s_fast = 200, 50, 5
    saved = images * (s_full - s_fast)
    assert images * s_full - images * s_fast == saved == 9000
    line = f"images={images} full={s_full} fast={s_fast} saved_steps={saved}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
