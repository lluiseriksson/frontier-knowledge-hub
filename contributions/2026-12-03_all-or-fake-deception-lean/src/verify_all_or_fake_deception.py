"""Exact-Q audit for arXiv:2612.02931 (Bin Han, Yao Zhu, Yufei Zhao,
Rafael F. Schaefer, Yong Liang Guan et al.):
All-or-fake AONT exact recovery, wrong-key plausible-fake shift, and
deceptive-security expected eavesdropper distortion advantage."""
from fractions import Fraction
import hashlib

def aont_encode(m1, m2, s1, s2, key):
    return (m1 + s1, m2 + s2, key - s1 - s2)

def aont_decode_sum(c1, c2, c3, guess_key):
    return c1 + c2 + c3 - guess_key

def main():
    checks = []
    # Exact AONT recovery with true key vs plausible fake with wrong key
    m1, m2 = 42, 17
    s1, s2 = 103, -29
    key = 77
    c1, c2, c3 = aont_encode(m1, m2, s1, s2, key)
    rec_true = aont_decode_sum(c1, c2, c3, key)
    rec_fake = aont_decode_sum(c1, c2, c3, key + 5)
    assert rec_true == m1 + m2 == 59
    assert rec_fake == (m1 + m2) - 5 == 54 != rec_true
    checks.append(f"aont:true={rec_true},fake={rec_fake},shift={rec_true - rec_fake}")

    # Expected distortion across D = 16 keys (4-bit short key):
    # True key prob = 1/16 (distortion 0); wrong key prob = 15/16
    # Abort distortion L_abort = 1 vs Deception distortion L_fake = 3/2
    D = 16
    l_abort = Fraction(1, 1)
    l_fake = Fraction(3, 2)
    e_abort = Fraction(D - 1, D) * l_abort
    e_fake = Fraction(D - 1, D) * l_fake
    assert e_fake - e_abort == Fraction(15, 32) > 0
    checks.append(f"distortion:E_abort={e_abort},E_fake={e_fake},gain={e_fake - e_abort}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("ALL_OR_FAKE_DECEPTION:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
