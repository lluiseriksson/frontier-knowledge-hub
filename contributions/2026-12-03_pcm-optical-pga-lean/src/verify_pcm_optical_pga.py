"""Exact-Q audit for arXiv:2612.01534 (Xishang Shi, Feng Wang, Yunhao Yao, Shenghang Zhou, Yulin Deng et al.):
Universal all-optical programmable gate array through integrated phase change material:
exact Boolean verification of universal logic synthesis from a single PCM optical NAND primitive:
NOT(x) = NAND(x, x), AND(x, y) = NOT(NAND(x, y)), OR(x, y) = NAND(NOT(x), NOT(y)),
and 4-NAND XOR(x, y) match exact truth tables across ALL inputs in {0, 1}^2!"""
import hashlib

def nand(a, b): return 0 if (a and b) else 1
def bnot(a): return nand(a, a)
def band(a, b): return bnot(nand(a, b))
def bor(a, b): return nand(bnot(a), bnot(b))
def bxor(a, b):
    t = nand(a, b)
    return nand(nand(a, t), nand(b, t))

def main():
    checks = []
    for a in (0, 1):
        assert bnot(a) == (1 - a)
        for b in (0, 1):
            assert band(a, b) == (a & b)
            assert bor(a, b) == (a | b)
            assert bxor(a, b) == (a ^ b)
    checks.append("pcm_optical_pga:nand_universal_not_and_or_xor=14/14")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("PCM_OPTICAL_PGA:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
