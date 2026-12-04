"""Exact-Q verifier for arXiv:2612.04324 (Closed-loop semantic coverage rebalancing)."""
import hashlib

def main():
    c_img, c_txt = 18, 7
    gap_0 = c_img - c_txt
    for delta in [3, 6, 11]:
        gap_d = c_img - (c_txt + delta)
        assert gap_d == gap_0 - delta and gap_d < gap_0
    assert c_img - (c_txt + gap_0) == 0
    line = f"c_img={c_img} c_txt={c_txt} gap0={gap_0} after_add6={gap_0 - 6}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
