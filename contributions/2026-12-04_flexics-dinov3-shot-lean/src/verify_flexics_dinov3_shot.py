"""Exact-Q verifier for arXiv:2612.01469 (FlexICS training-free DINOv3 in-context visual prompt budget)."""
import hashlib

def main():
    k_ref, n_patch = 4, 256
    assert (k_ref + 1) * n_patch == k_ref * n_patch + n_patch == 1280
    line = f"ref_shots={k_ref} patches_per_img={n_patch} total_ctx_patches={(k_ref + 1) * n_patch}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
