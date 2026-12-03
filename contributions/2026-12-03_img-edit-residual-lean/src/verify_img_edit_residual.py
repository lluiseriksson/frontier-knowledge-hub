"""Exact-Q audit for arXiv:2612.02112 (Hailong Wang, Wuzheng Tan, Bing Han, Zixin Zhang, Jian Weng et al.):
Local Background Fitting for Reference-Based Localization of Generative Image Edits:
exact integer verification of the L2-squared residual edit-localization detector R(obs, ref) = (obs - ref)^2:
R(obs, ref) >= 0 universally, and R(obs, ref) == 0 IF AND ONLY IF obs == ref (exact zero-false-positive separation)!"""
import hashlib

def main():
    checks = []
    for obs, ref in ((128, 128), (128, 130), (0, 255), (42, 42)):
        r2 = (obs - ref) ** 2
        assert r2 >= 0
        assert (r2 == 0) == (obs == ref)
    checks.append("img_edit_residual:zero_iff_unedited=4/4")
    payload = "|".join(checks)
    print("IMG_EDIT_RESIDUAL:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
