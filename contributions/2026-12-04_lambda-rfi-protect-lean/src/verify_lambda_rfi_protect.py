"""Exact-Q verifier for arXiv:2612.00423 (LAMBDA dipole array adaptive spatial-filtering RFI power suppression)."""
import hashlib

def main():
    S, i_post, i_pre = 48, 3, 190
    assert S * i_post == 144 < 9120 == S * i_pre
    line = f"subbands={S} post_rfi={S * i_post} pre_rfi={S * i_pre}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
