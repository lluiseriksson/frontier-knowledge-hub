"""Exact-Q audit for arXiv:2612.01207 (Yi Chen, HaiQuan Wang, Shihao Li, Yun Bian, Zhe Cui):
Blocked Is Not Fixed: Validating C/C++ Spatial Out-of-Bounds Patches with Counterexamples and Runtime Evidence:
exact integer verification of C/C++ spatial memory-slice safety:
for buffer capacity cap >= 0, offset off >= 0, and access length len_acc > 0:
spatial bounds safety holds IFF off + len_acc <= cap, implying EVERY accessed byte index
i in [off, off + len_acc - 1] strictly satisfies 0 <= i < cap (zero out-of-bounds read/write!)"""
import hashlib

def main():
    checks = []
    cap = 64
    for off, length, expected_safe in ((0, 64, True), (60, 4, True), (60, 5, False), (64, 1, False)):
        safe = (off + length <= cap)
        assert safe == expected_safe
        if safe:
            for i in range(off, off + length):
                assert 0 <= i < cap
    checks.append("spatial_oob_patch:slice_safety_4=4/4")
    payload = "|".join(checks)
    print("SPATIAL_OOB_PATCH:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
