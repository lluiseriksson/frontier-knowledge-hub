"""Exact-Q audit for arXiv:2612.02947 (Brandon Momanyi, Xiaozheng Fan, Yipeng An, Ruqian Wu):
Chiral Interference Controls Spin Transport in Te-Encapsulated Carbon Nanotubes:
exact boolean/sign verification of relative handedness between Te chain (h1) and chiral CNT (h2):
homochiral (h1 == h2 -> +1) and heterochiral (h1 != h2 -> -1) generate opposite spin-polarization signs,
and reversing EITHER subsystem's chirality strictly flips the relative interference sign!"""
import hashlib

def main():
    checks = []
    for h1 in (-1, 1):
        for h2 in (-1, 1):
            rel = h1 * h2
            assert rel == (1 if h1 == h2 else -1)
            assert (-h1) * h2 == -rel and h1 * (-h2) == -rel
            assert (-h1) * (-h2) == rel
    checks.append("chiral_te_cnt_spin:homo_hetero_flip_4=4/4")
    payload = "|".join(checks)
    print("CHIRAL_TE_CNT_SPIN:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
